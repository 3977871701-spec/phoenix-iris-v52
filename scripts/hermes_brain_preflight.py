#!/usr/bin/env python3
"""全栈安装前探测：Hermes 是否已在 config.yaml 配好默认模型 + Base URL。

若就绪，由 install_full_stack.sh `eval "$(python3 … --export-bash)"` 导出变量，
供 bundled/phoenix_v513/install.sh [6/7] 走「与 Hermes 对齐」快速路径，避免冷启动用户重复填 URL/模型。

未就绪（无 config、缺 yaml、缺字段）时导出 PHOENIX_HERMES_PREFLIGHT_READY=0。
环境变量 PHOENIX_FORCE_BRAIN_MODEL_WIZARD=1 时强制 0（调试用）。"""
from __future__ import annotations

import os
import shlex
import sys
from pathlib import Path


def _emit(name: str, value: str) -> None:
    print(f"export {name}={shlex.quote(value)}")


def main() -> int:
    if os.environ.get("PHOENIX_FORCE_BRAIN_MODEL_WIZARD", "").strip() in ("1", "true", "yes", "YES"):
        print("export PHOENIX_HERMES_PREFLIGHT_READY=0")
        return 0

    try:
        import yaml  # type: ignore
    except ImportError:
        print("export PHOENIX_HERMES_PREFLIGHT_READY=0")
        return 0

    home = Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes")).expanduser()
    cfg_path = home / "config.yaml"
    if not cfg_path.is_file():
        print("export PHOENIX_HERMES_PREFLIGHT_READY=0")
        return 0

    try:
        raw = cfg_path.read_text(encoding="utf-8", errors="replace")
        data = yaml.safe_load(raw) if raw.strip() else None
    except Exception:
        print("export PHOENIX_HERMES_PREFLIGHT_READY=0")
        return 0

    if not isinstance(data, dict):
        print("export PHOENIX_HERMES_PREFLIGHT_READY=0")
        return 0

    default: str | None = None
    base_url: str | None = None
    api_key_raw: str | None = None
    fallback_model: str | None = None

    mb = data.get("model")
    if isinstance(mb, dict):
        default = mb.get("default") or mb.get("model")
        base_url = mb.get("base_url") or mb.get("baseUrl")
        api_key_raw = mb.get("api_key") or mb.get("apiKey")
        fb = mb.get("fallback")
        if isinstance(fb, str):
            fallback_model = fb.strip() or None
        elif isinstance(fb, dict):
            fallback_model = (fb.get("model") or fb.get("default") or "") or None
            if fallback_model:
                fallback_model = str(fallback_model).strip() or None

    if isinstance(data.get("default_model"), str) and not default:
        default = data.get("default_model")

    default_s = (default or "").strip() if isinstance(default, str) else ""
    base_s = (base_url or "").strip() if isinstance(base_url, str) else ""

    if not default_s or not base_s:
        print("export PHOENIX_HERMES_PREFLIGHT_READY=0")
        return 0

    # 粗校验：像 model id（允许 vendor/id、点号、横线）
    ok = True
    for ch in default_s:
        if ch.isalnum() or ch in "/._-:":
            continue
        ok = False
        break
    if not ok or len(default_s) > 200:
        print("export PHOENIX_HERMES_PREFLIGHT_READY=0")
        return 0

    if not (base_s.startswith("http://") or base_s.startswith("https://")):
        print("export PHOENIX_HERMES_PREFLIGHT_READY=0")
        return 0

    prov = "hermes-import"
    if "/" in default_s:
        seg = default_s.split("/", 1)[0].strip()
        if seg and all(c.isalnum() or c in "_-" for c in seg):
            prov = seg

    print("export PHOENIX_HERMES_PREFLIGHT_READY=1")
    _emit("PHOENIX_PREFLIGHT_DAILY_MODEL", default_s)
    _emit("PHOENIX_PREFLIGHT_BASE_URL", base_s)
    _emit("PHOENIX_PREFLIGHT_PROVIDER", prov)
    if fallback_model:
        _emit("PHOENIX_PREFLIGHT_FALLBACK_MODEL", fallback_model)

    if api_key_raw and isinstance(api_key_raw, str):
        ak = api_key_raw.strip()
        if ak and not ak.startswith("${"):
            _emit("PHOENIX_PREFLIGHT_INLINE_KEY", ak)

    return 0


if __name__ == "__main__":
    if "--export-bash" in sys.argv:
        raise SystemExit(main())
    print("用法: python3 hermes_brain_preflight.py --export-bash", file=sys.stderr)
    raise SystemExit(2)
