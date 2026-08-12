#!/usr/bin/env python3
"""Merge mcp_servers.phoenix_v52 into Hermes config without removing other servers (e.g. 5.1.3)."""
from __future__ import annotations

import argparse
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    import yaml
except ImportError:
    print("需要 PyYAML：请先在本项目 venv 中执行 pip install pyyaml", file=sys.stderr)
    sys.exit(2)


def resolve_default_config_path() -> Path:
    """与大脑 install.sh / hermes_brain_preflight 一致：尊重 HERMES_HOME。"""
    hh = (os.environ.get("HERMES_HOME") or "").strip()
    if hh:
        return (Path(hh).expanduser() / "config.yaml").resolve()
    return (Path.home() / ".hermes" / "config.yaml").resolve()


def _load(path: Path) -> dict:
    if not path.exists():
        return {}
    raw = path.read_text(encoding="utf-8")
    data = yaml.safe_load(raw)
    if data is None:
        return {}
    if not isinstance(data, dict):
        head = raw[:240].replace("\n", " ")
        raise ValueError(
            f"{path} 根节点必须是 YAML 映射（dict），当前为 {type(data).__name__}。"
            " Iris 需要把 `mcp_servers:` 写在同一文件顶层；若 Hermes 使用自定义配置目录，"
            "请先 `export HERMES_HOME=...` 再运行合并。片段: "
            f"{head!r}"
        )
    return data


def merge(config_path: Path, mcp_bin: str, dry_run: bool) -> int:
    config_path = config_path.expanduser()
    mcp_bin = str(Path(mcp_bin).expanduser().resolve())

    data = _load(config_path)
    mcp_servers = data.get("mcp_servers")
    if mcp_servers is None:
        data["mcp_servers"] = {}
        mcp_servers = data["mcp_servers"]
    if not isinstance(mcp_servers, dict):
        raise ValueError("config 中 mcp_servers 必须是映射（字典）")

    block = {"command": mcp_bin, "args": []}
    action = "更新" if "phoenix_v52" in mcp_servers else "新增"
    mcp_servers["phoenix_v52"] = block

    if dry_run:
        print(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, default_flow_style=False))
        return 0

    config_path.parent.mkdir(parents=True, exist_ok=True)
    if config_path.exists():
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        bak = config_path.with_name(f"{config_path.name}.phoenix_v52_bak_{ts}")
        shutil.copy2(config_path, bak)
        print(f"已备份原配置 → {bak}")

    text = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, default_flow_style=False)
    config_path.write_text(text, encoding="utf-8")
    print(f"已{action} mcp_servers.phoenix_v52 → {config_path}")
    print("请重启 Hermes / gateway 使 MCP 生效。")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="将 phoenix_v52 MCP 合并进 Hermes config.yaml")
    ap.add_argument(
        "--mcp-bin",
        required=True,
        help="phoenix-v52-mcp 可执行文件绝对路径",
    )
    ap.add_argument(
        "--config",
        default=None,
        help="Hermes 配置文件路径（默认 $HERMES_HOME/config.yaml，未设置则 ~/.hermes/config.yaml）",
    )
    ap.add_argument("--dry-run", action="store_true", help="只打印合并结果，不写文件")
    args = ap.parse_args()
    cfg = Path(args.config) if args.config else resolve_default_config_path()
    try:
        return merge(cfg, args.mcp_bin, args.dry_run)
    except Exception as e:
        print(f"合并失败（已跳过写入）：{e}", file=sys.stderr)
        print("请手动将 mcp_servers.phoenix_v52 写入 config.yaml。", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
