#!/usr/bin/env bash
# 仅 macOS：校验系统后调用全栈编排（大脑 + V5.2）。
# 在非 Darwin 上拒绝执行。
set -euo pipefail

if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "install_macos_only.sh: 本脚本仅支持 macOS（Darwin）。当前: $(uname -s)" >&2
  exit 2
fi

V52="$(cd "$(dirname "$0")/.." && pwd)"
echo ""
echo "=== Iris · macOS 专用安装 ==="
echo "系统: macOS $(sw_vers -productVersion) ($(uname -m))"
echo "V5.2 目录: $V52"
echo ""

exec bash "$V52/scripts/install_full_stack.sh"
