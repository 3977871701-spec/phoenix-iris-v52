#!/usr/bin/env bash
# 为单个文件设置访达自定义图标（PNG）。依赖 Finder、仅 macOS。
# 注意：较新 macOS 上 Finder 常拒绝对 .zip 设置 PNG 图标（AppleScript execution error）；zip 请以双火焰文件名区分。
# 用法：bash apply_finder_icon_to_file.sh /path/to/file.zip /path/to/icon.png
# 失败时退出 1（打包脚本可 || true 忽略）。
set -euo pipefail
TARGET="${1:?need target file}"
ICON="${2:?need icon png}"
if [[ ! -f "$TARGET" || ! -f "$ICON" ]]; then
  echo "apply_finder_icon: missing file" >&2
  exit 1
fi
if [[ "$(uname -s)" != "Darwin" ]]; then
  exit 1
fi
export _IRIS_TARGET="$TARGET"
export _IRIS_ICON="$ICON"
/usr/bin/osascript <<'OSA'
set zp to system attribute "_IRIS_TARGET"
set pp to system attribute "_IRIS_ICON"
if zp is missing value or pp is missing value or zp is "" or pp is "" then
  error "missing env"
end if
tell application "Finder"
  set zf to (POSIX file zp) as alias
  set ic to read (POSIX file pp) as «class PNGf»
  set icon of zf to ic
end tell
OSA
