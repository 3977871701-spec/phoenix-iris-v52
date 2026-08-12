#!/usr/bin/env bash
# 构建 Mac 学员目录 → 在【桌面根目录】生成 **一个** zip（默认），文件名 **Phoenix🔥🔥Iris_macOS_日期时间.zip**，直接发给学员即可。
# 可选：设 IRIS_ZIP_IN_DESKTOP_FOLDER=1 时改为放进桌面子文件夹（见脚本内说明）。
# 解压后根目录即：安装说明 / 一键安装 / bundled / phoenix_v52。
#
# 用法（在「桌面包根」、与 phoenix_v52 同级）：
#   bash phoenix_v52/scripts/package_iris_macos_desktop_zip.sh
#
# 须先已打入完整大脑：prepare_iris_bundled_brain + verify（否则 build 会失败）。
# 仅本地空目录调试：
#   PHOENIX_ALLOW_EMPTY_BRAIN_ZIP=1 bash phoenix_v52/scripts/package_iris_macos_desktop_zip.sh
#
# 环境变量：
#   DESKTOP — 覆盖桌面路径（默认 $HOME/Desktop）
#   IRIS_ZIP_IN_DESKTOP_FOLDER=1 — 把 zip 放进桌面子文件夹（默认 **Iris_Mac安装包_这里解压**），并写「请先看我.txt」
#   IRIS_DESKTOP_FOLDER — 与上一项联用：子文件夹名（勿含路径分隔符）
#   OUT     — 与 build_macos_only_delivery.sh 相同
#   IRIS_RELEASE_TAG — 可选批次后缀
#   PHOENIX_ZIP_ASCII_TWIN=1 — 桌面再复制一份纯 ASCII 文件名 zip（与主包同目录）
#   PHOENIX_ZIP_TRY_FINDER_ICON=1 — 实验：访达自定义图标（多数系统对 .zip 无效）
#   PHOENIX_SKIP_FINDER_REVEAL=1 — 不自动 reveal / 不弹通知
#   PHOENIX_KEEP_OLD_IRIS_FOLDER_ZIPS=1 — 子文件夹模式下保留该夹子里旧 zip
set -euo pipefail

PKG="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${OUT:-$PKG/dist/Phoenix_Iris_Mac_only_r1}"
DESK="${DESKTOP:-$HOME/Desktop}"
STAMP="$(date +%Y%m%d_%H%M)"
TAG_RAW="${IRIS_RELEASE_TAG:-}"
TAG_SAFE=""
if [[ -n "$TAG_RAW" ]]; then
  TAG_SAFE="$(printf '%s' "$TAG_RAW" | tr -c 'a-zA-Z0-9._-' '_' | sed 's/^_\+//;s/_\+$//')"
  if [[ -n "$TAG_SAFE" ]]; then
    TAG_SAFE="_${TAG_SAFE}"
  fi
fi

ZIPNAME="Phoenix🔥🔥Iris_macOS_${STAMP}${TAG_SAFE}.zip"
if [[ "${PHOENIX_ALLOW_EMPTY_BRAIN_ZIP:-}" == "1" ]]; then
  ZIPNAME="Phoenix🔥🔥Iris_macOS_${STAMP}${TAG_SAFE}_DEV_缺513勿发学员.zip"
fi

USE_FOLDER="${IRIS_ZIP_IN_DESKTOP_FOLDER:-0}"
IRIS_DESKTOP_FOLDER="${IRIS_DESKTOP_FOLDER:-Iris_Mac安装包_这里解压}"
DROP_FOLDER="$DESK/$IRIS_DESKTOP_FOLDER"

if [[ "$USE_FOLDER" == "1" ]]; then
  ZIP="$DROP_FOLDER/$ZIPNAME"
else
  ZIP="$DESK/$ZIPNAME"
fi

if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "FAIL: 本脚本仅用于 macOS（ditto / 桌面路径）。" >&2
  exit 1
fi

mkdir -p "$DESK"

echo "==> 构建分发目录（含完整 bundled/phoenix_v513 时才会成功）"
bash "$PKG/scripts/build_macos_only_delivery.sh"

if [[ ! -d "$OUT" ]]; then
  echo "FAIL: 缺少输出目录 $OUT" >&2
  exit 1
fi

echo "==> 写入 zip 根内「分发包标识」"
{
  echo "【分发包标识】若群里曾发过旧 zip，请以本文件与下方文件名为准。"
  echo "主包文件名以 **双火焰 Phoenix🔥🔥Iris** 开头，便于与旧版单火 zip 区分。"
  echo ""
  echo "【学员 · 第一步 — 必做】解压后双击解压根里的「一键安装_Mac.command」，等终端跑完。"
  echo "与爱马仕里聊天、让机器人「口述帮你装」不算安装，也不会可靠接上 phoenix_v52 卫星。"
  if [[ "$USE_FOLDER" == "1" ]]; then
    echo "桌面投递子文件夹名: ${IRIS_DESKTOP_FOLDER}"
  else
    echo "安装包位置: 桌面根目录（与「访达 → 桌面」里其它文件并列）"
  fi
  echo "生成时间（打包机本地）: ${STAMP}"
  echo "zip 文件名: ${ZIPNAME}"
  if [[ -n "$TAG_RAW" ]]; then echo "发行/批次标签 IRIS_RELEASE_TAG: ${TAG_RAW}"; fi
  echo "解压后请从 README_安装_Mac专用.md 或 一键安装_Mac.command 开始。"
} >"$OUT/00_分发包标识.txt"

if [[ "$USE_FOLDER" == "1" ]]; then
  echo "==> 子文件夹模式：$DROP_FOLDER"
  mkdir -p "$DROP_FOLDER"
  if [[ "${PHOENIX_KEEP_OLD_IRIS_FOLDER_ZIPS:-}" != "1" ]]; then
    find "$DROP_FOLDER" -maxdepth 1 -type f \( -iname '*.zip' \) -delete 2>/dev/null || true
  fi
  cat >"$DROP_FOLDER/请先看我.txt" <<TXT
【Iris Mac 安装包】本文件夹在桌面。请只解压里面的 zip（Phoenix 双火焰 🔥🔥 开头），再按 README_安装_Mac专用 操作。
TXT
fi

echo "==> 打包 zip → $ZIP"
rm -f "$ZIP"
if [[ "$USE_FOLDER" == "1" ]]; then
  mkdir -p "$DROP_FOLDER"
fi
(cd "$OUT" && ditto -c -k --sequesterRsrc . "$ZIP")

if ! unzip -l "$ZIP" 2>/dev/null | grep -F 'bundled/phoenix_v513/install.sh' >/dev/null; then
  echo "FAIL: zip 内缺少 bundled/phoenix_v513/install.sh（禁止发给学员），已删除 $ZIP" >&2
  rm -f "$ZIP"
  exit 1
fi

echo ""
echo "OK: $ZIP"
echo "发给学员：把上面路径里的 **${ZIPNAME}** 直接发出去即可（或从访达拖进微信）。"
ls -lh "$ZIP"

ICON_SRC="$PKG/packaging/Iris_zip_finder_icon.png"
if [[ "${PHOENIX_ZIP_TRY_FINDER_ICON:-}" == "1" && -f "$ICON_SRC" ]]; then
  echo "==> 尝试设置访达自定义图标（可能失败）"
  bash "$PKG/scripts/apply_finder_icon_to_file.sh" "$ZIP" "$ICON_SRC" || echo "    ⚠️  图标跳过" >&2
fi

if [[ "${PHOENIX_ZIP_ASCII_TWIN:-}" == "1" ]]; then
  ASCII_ZIP="$DESK/Phoenix_Iris_macOS_${STAMP}${TAG_SAFE}.zip"
  if [[ "$USE_FOLDER" == "1" ]]; then
    ASCII_ZIP="$DROP_FOLDER/Phoenix_Iris_macOS_${STAMP}${TAG_SAFE}.zip"
  fi
  rm -f "$ASCII_ZIP"
  cp -f "$ZIP" "$ASCII_ZIP"
  echo "OK（ASCII 副本）: $ASCII_ZIP"
  ls -lh "$ASCII_ZIP"
fi

if [[ "${PHOENIX_SKIP_FINDER_REVEAL:-}" != "1" ]]; then
  echo "==> Finder 中定位安装包"
  open -R "$ZIP" 2>/dev/null || true
  if [[ "$USE_FOLDER" == "1" ]]; then
    osascript -e "display notification \"桌面 → 文件夹「${IRIS_DESKTOP_FOLDER}」→ ${ZIPNAME}\" with title \"Iris 桌面包已就绪\"" 2>/dev/null || true
  else
    osascript -e "display notification \"桌面上已生成：${ZIPNAME}（直接发学员）\" with title \"Iris 桌面包已就绪\"" 2>/dev/null || true
  fi
fi

echo "解压后可见：00_分发包标识.txt、README_安装_Mac专用.md、一键安装_Mac.command、bundled/、phoenix_v52/ 等。"
