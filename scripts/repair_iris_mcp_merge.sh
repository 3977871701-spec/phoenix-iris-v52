#!/usr/bin/env bash
# 仅补写 Hermes config 中的 mcp_servers.phoenix_v52（不重建 venv）。
# 用法：在「phoenix_v52」目录下（与 pyproject.toml 同级），且已存在 .venv：
#   bash scripts/repair_iris_mcp_merge.sh
# 若 Hermes 配置不在默认家目录：
#   export HERMES_HOME=/path/to/hermes  # 内含 config.yaml
#   bash scripts/repair_iris_mcp_merge.sh
set -euo pipefail
PKG="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PKG"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
CFG="${HERMES_HOME}/config.yaml"
BIN="$PKG/.venv/bin/phoenix-v52-mcp"
if [[ ! -x "$BIN" ]]; then
  echo "未找到可执行文件: $BIN" >&2
  echo "请先在 $PKG 跑完一键安装（创建 .venv），或自行指定：" >&2
  echo "  python3 \"$PKG/scripts/merge_hermes_mcp_config.py\" --mcp-bin <phoenix-v52-mcp绝对路径> --config \"$CFG\"" >&2
  exit 1
fi
python3 "$PKG/scripts/merge_hermes_mcp_config.py" --mcp-bin "$BIN" --config "$CFG"
echo "OK: 已写入 $CFG 。请完全退出并重启 Hermes / gateway。"
