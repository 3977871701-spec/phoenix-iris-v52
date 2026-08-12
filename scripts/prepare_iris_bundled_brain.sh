#!/usr/bin/env bash
# 发行前一步：把已解压的 5.1.3 同步到「桌面包根」与 phoenix_v52 平级的 bundled/phoenix_v513/（与 install_full_stack 约定一致）。
# 用法：bash /path/to/phoenix_v52/scripts/prepare_iris_bundled_brain.sh /path/to/大脑解压根
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
V52="$(cd "$SCRIPT_DIR/.." && pwd)"
REL="$(cd "$V52/.." && pwd)"
DEST="$REL/bundled/phoenix_v513"

if [[ $# -lt 1 || ! -d "${1:-}" ]]; then
  echo "用法: $0 <大脑解压根目录>"
  echo "示例: $0 ~/Downloads/phoenix_v513"
  exit 1
fi

SRC="$(cd "$1" && pwd)"
mkdir -p "$(dirname "$DEST")"

if command -v rsync >/dev/null 2>&1; then
  mkdir -p "$DEST"
  rsync -a --delete "$SRC/" "$DEST/"
else
  rm -rf "$DEST"
  mkdir -p "$DEST"
  cp -R "$SRC"/. "$DEST/"
fi

echo "OK: 已写入 $DEST"
echo "下一步: bash \"$V52/scripts/verify_iris_release_bundle.sh\" 再打 zip。"
