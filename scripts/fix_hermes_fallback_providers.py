#!/usr/bin/env python3
"""将 ~/.hermes/config.yaml 里错误的 fallback_providers 规范为 Hermes 可识别的 dict 列表。

修复内容（与 post_install_status ⑩ 对齐）：
- YAML 里该项若是「标量字符串」且为占位符（`"[]"`、`null` 等）→ 写成真正的 **空列表**（消除体检误报）。
- 列表里「纯字符串」项改为 {provider: 该串, model: 默认模型 id}。

默认模型 id 取自 config 的 model.default，或由 --model 指定。
无默认模型且存在需修复项时，--apply 会失败并提示。

默认仅打印计划（dry-run）；加 --apply 才写回（先备份 config.yaml）。

环境变量 PHOENIX_SKIP_FALLBACK_PROVIDERS_FIX=1 时 install_one_click 不会调用本脚本。
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def _hermes_config() -> Path:
    hh = os.environ.get("HERMES_HOME", "").strip()
    base = Path(hh).expanduser() if hh else Path.home() / ".hermes"
    return base / "config.yaml"


def _default_model(data: dict[str, Any], override: str | None) -> str | None:
    if override and override.strip():
        return override.strip()
    m = data.get("model")
    if isinstance(m, dict):
        v = m.get("default")
        if isinstance(v, str) and v.strip():
            return v.strip()
    return None


def _normalize_fp_value(raw: Any) -> tuple[str, list[Any], list[str]]:
    """返回 (动作, 中间列表, 说明行).

    动作: noop | empty | convert | error
    """
    notes: list[str] = []
    if raw is None:
        return "noop", [], []
    if isinstance(raw, str):
        s = raw.strip()
        if not s:
            return "noop", [], []
        # YAML 里误写成 quoted "[]" / "null" 等 → 规范为真正的空列表（体检不再报标量）
        if s in ("[]", "{}", "~") or s.lower() == "null":
            notes.append(f"标量字符串 fallback_providers={s!r}（占位）→ YAML 空列表 []")
            return "empty", [], notes
        notes.append(f"标量字符串 fallback_providers={s!r} → 单条 dict 列表")
        return "convert", [s], notes
    if not isinstance(raw, list):
        notes.append(f"无法处理类型 {type(raw).__name__}，请手改 YAML")
        return "error", [], notes
    out: list[Any] = []
    changed = False
    for i, entry in enumerate(raw):
        if isinstance(entry, str) and entry.strip():
            notes.append(f"[{i}] 字符串 {entry!r} → dict(provider + model)")
            out.append(entry.strip())
            changed = True
        else:
            out.append(entry)
    if not changed:
        return "noop", [], []
    return "convert", out, notes


def _build_fixed_list(items: list[Any], default_model: str) -> list[Any]:
    fixed: list[Any] = []
    for entry in items:
        if isinstance(entry, str) and entry.strip():
            p = entry.strip()
            fixed.append({"provider": p, "model": default_model})
        elif isinstance(entry, dict):
            fixed.append(dict(entry))
        elif entry is None or (isinstance(entry, str) and not entry.strip()):
            continue
        else:
            print(f"[WARN] 跳过无法识别的 fallback_providers 项: {entry!r}", file=sys.stderr)
    return fixed


def main() -> int:
    ap = argparse.ArgumentParser(description="Fix Hermes config.yaml fallback_providers format.")
    ap.add_argument("--config", type=Path, default=None, help="默认 $HERMES_HOME/config.yaml 或 ~/.hermes/config.yaml")
    ap.add_argument("--model", default=None, help="覆盖从 YAML 读取的 model.default")
    ap.add_argument("--apply", action="store_true", help="写回文件（否则只打印计划）")
    args = ap.parse_args()
    cfg_path = (args.config or _hermes_config()).expanduser().resolve()
    if not cfg_path.is_file():
        print(f"(skip) 无配置文件: {cfg_path}")
        return 0

    try:
        import yaml  # type: ignore
    except ImportError:
        print("ERROR: 需要 PyYAML（pip install pyyaml）", file=sys.stderr)
        return 1

    text = cfg_path.read_text(encoding="utf-8")
    try:
        data = yaml.safe_load(text)
    except Exception as e:
        print(f"ERROR: 无法解析 YAML: {e}", file=sys.stderr)
        return 1
    if not isinstance(data, dict):
        print("(skip) 根节点不是 mapping")
        return 0

    raw_fp = data.get("fallback_providers")
    kind, interim, struct_notes = _normalize_fp_value(raw_fp)
    if kind == "noop":
        return 0
    if kind == "error":
        for n in struct_notes:
            print(f"[!] {n}")
        return 1

    default_model: str | None = None
    if kind == "convert":
        default_model = _default_model(data, args.model)
        if not default_model:
            print(
                "[!] 无法自动修复：config 中缺少 model.default，且未传 --model。\n"
                "    请在 Hermes 里设好默认模型，或执行：\n"
                f"    python3 {Path(__file__).resolve()} --model '你的渠道/模型id' --apply",
                file=sys.stderr,
            )
            return 1

    if kind == "empty":
        fixed_list: list[Any] = []
    else:
        fixed_list = _build_fixed_list(interim, default_model or "")

    # 检测是否真的与当前解析结果不同（避免无谓写盘）
    def fp_sig(x: Any) -> str:
        try:
            return json.dumps(x, sort_keys=True, ensure_ascii=False)
        except TypeError:
            return repr(x)

    if fp_sig(raw_fp) == fp_sig(fixed_list):
        return 0

    for n in struct_notes:
        print(f"计划: {n}")
    if kind == "empty":
        print("计划: fallback_providers 将设为 **空列表 []**（关闭无效标量占位；需要降级链时再手加成 dict 列表）。")
    else:
        print(f"计划: fallback_providers 将设为 {len(fixed_list)} 条 dict（model 用 {default_model!r}）。")
    if not args.apply:
        print("（未加 --apply，未修改文件。安装一键会带 --apply 调用。）")
        return 0

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    bak = cfg_path.with_name(f"config.yaml.bak_phoenix_{stamp}")
    shutil.copy2(cfg_path, bak)
    print(f"已备份: {bak}")

    data["fallback_providers"] = fixed_list
    new_text = yaml.dump(
        data,
        allow_unicode=True,
        default_flow_style=False,
        sort_keys=False,
        width=120,
    )
    cfg_path.write_text(new_text, encoding="utf-8")
    print(f"已写回: {cfg_path}")
    print("请重启 Hermes gateway 使配置生效。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
