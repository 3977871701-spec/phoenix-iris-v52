#!/bin/bash
# Mac 专用一键：仅调用 macOS 全栈编排（不含 Windows）。
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$HERE"
if [[ ! -f "$ROOT/phoenix_v52/scripts/install_macos_only.sh" ]]; then
  echo "未找到 phoenix_v52/scripts/install_macos_only.sh。请把本文件放在与 phoenix_v52 同级的解压根目录。" >&2
  exit 1
fi
cd "$ROOT" || exit 1
osascript -e 'display dialog "Iris（Mac 专用）将开始全栈安装。请保持网络畅通，点「好」继续。" buttons {"好"} default button 1' 2>/dev/null || true
exec bash "$ROOT/phoenix_v52/scripts/install_macos_only.sh"
