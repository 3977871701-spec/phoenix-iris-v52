#!/bin/bash
# macOS: chmod +x Iris_Install_macOS.command, then double-click (or run from Terminal).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
if [[ -f "$HERE/phoenix_v52/scripts/install_full_stack.sh" ]]; then
  ROOT="$HERE"
elif [[ -f "$HERE/../phoenix_v52/scripts/install_full_stack.sh" ]]; then
  ROOT="$(cd "$HERE/.." && pwd)"
else
  echo "Cannot find phoenix_v52 next to this script or one level up." >&2
  exit 1
fi
cd "$ROOT" || exit 1
osascript -e 'display dialog "Iris full install will start. Keep network on. Click OK to continue." buttons {"OK"} default button 1' 2>/dev/null || true
bash "./phoenix_v52/scripts/install_full_stack.sh"
EC=$?
if [[ "$EC" -eq 0 ]]; then
  if command -v osascript >/dev/null 2>&1; then
    osascript <<'OSA'
display dialog "Iris 已装完。

刚才黑色窗口里出现的「融合体检」表是自动跑的，不用再去终端敲命令。

接下来：打开 Hermes 使用即可。若看不到不死鸟相关工具，请完全退出 Hermes 再开一次。

（界面上的 v0.12 等常为 Hermes 自带版本号；不死鸟皮肤以安装器写入的 phoenix 皮肤为准。）" buttons {"好"} default button 1
OSA
  fi
fi
exit "$EC"
