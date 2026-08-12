#!/usr/bin/env bash
# 生成「仅 macOS」学员分发目录：zip 内必须已含完整 5.1.3 大脑 + phoenix_v52（Iris 一体包）。
# 桌面包根 = phoenix_v52 的上一级目录；大脑必须在 桌面包根/bundled/phoenix_v513/
#
# 用法（在「桌面包根」下执行，且 bundled 已打入完整大脑）：
#   bash phoenix_v52/scripts/build_macos_only_delivery.sh
#
# 若仅有空 bundled、仅供开发目录结构：
#   PHOENIX_ALLOW_EMPTY_BRAIN_ZIP=1 bash phoenix_v52/scripts/build_macos_only_delivery.sh
#
# 输出：phoenix_v52/dist/Phoenix_Iris_Mac_only_r1/
set -euo pipefail

PKG="$(cd "$(dirname "$0")/.." && pwd)"
REL="$(cd "$PKG/.." && pwd)"
BRAIN="$REL/bundled/phoenix_v513"
OUT="${OUT:-$PKG/dist/Phoenix_Iris_Mac_only_r1}"

allow_empty="${PHOENIX_ALLOW_EMPTY_BRAIN_ZIP:-}"

has_install=0
if [[ -f "$BRAIN/install.sh" || -f "$BRAIN/install.ps1" || -f "$BRAIN/install.bat" ]]; then
  has_install=1
fi

if [[ ! -d "$BRAIN" || "$has_install" -ne 1 ]]; then
  if [[ "$allow_empty" == "1" ]]; then
    echo "[WARN] PHOENIX_ALLOW_EMPTY_BRAIN_ZIP=1 — 将生成不含完整大脑的目录（禁止发给学员）。" >&2
  else
    echo "" >&2
    echo "FAIL: Iris 学员包必须「一个压缩包内含完整 5.1.3」，不能只有 5.2。" >&2
    echo "当前缺少: ${BRAIN} （或其中无 install.sh|install.ps1|install.bat）。" >&2
    echo "" >&2
    echo "请先在「桌面包根」（与 phoenix_v52 同级）打入大脑，例如：" >&2
    echo "  bash \"$PKG/scripts/prepare_iris_bundled_brain.sh\" <你的5.1.3解压根路径>" >&2
    echo "  bash \"$PKG/scripts/verify_iris_release_bundle.sh\"" >&2
    echo "然后再运行本脚本。仅开发结构可设 PHOENIX_ALLOW_EMPTY_BRAIN_ZIP=1" >&2
    exit 1
  fi
fi

if [[ -d "$BRAIN" && "$has_install" -eq 1 && "$allow_empty" != "1" ]]; then
  echo "==> 校验 bundled 大脑（verify_iris_release_bundle.sh）"
  bash "$PKG/scripts/verify_iris_release_bundle.sh"
fi

rm -rf "$OUT"
mkdir -p "$OUT"

echo "==> Copy Mac-only root docs"
for f in \
  "00_本包仅适用于macOS.txt" \
  "README_安装_Mac专用.md" \
  "USAGE_Hermes与五档_纯使用说明.md" \
  "IRIS_安装交互全流程清单.md" \
  "IRIS_学员_融合与皮肤自检（转发用）.txt" \
  "一键安装_Mac.command" \
  "Iris_README_Mac_only.txt"; do
  cp "$PKG/delivery_macos_only/$f" "$OUT/"
done
chmod +x "$OUT/一键安装_Mac.command" 2>/dev/null || true

echo "==> rsync phoenix_v52 (exclude Windows-only artifacts)"
mkdir -p "$OUT/phoenix_v52"
rsync -a \
  --exclude '.venv/' \
  --exclude '**/__pycache__/' \
  --exclude '.git/' \
  --exclude 'dist/' \
  --exclude 'packaging/Iris_Install_Windows.bat' \
  --exclude 'packaging/Iris_Install_Windows_WSL.bat' \
  --exclude 'packaging/Iris_Install_Linux.sh' \
  --exclude 'install_windows.bat' \
  --exclude 'scripts/install_full_stack.ps1' \
  --exclude 'scripts/install.ps1' \
  --exclude 'scripts/windows_utf8_console.ps1' \
  --exclude 'scripts/install_one_click.bat' \
  --exclude 'scripts/prepare_iris_bundled_brain.ps1' \
  --exclude 'scripts/pack_desktop_windows_bundle.sh' \
  --exclude 'scripts/verify_windows_release_encoding.sh' \
  "$PKG/" "$OUT/phoenix_v52/"

echo "==> Replace packaging README / Iris_README with Mac-only text (no Windows refs)"
cp "$PKG/delivery_macos_only/packaging_Iris_README_仅Mac.txt" "$OUT/phoenix_v52/packaging/Iris_README.txt"
cp "$PKG/delivery_macos_only/packaging_README_仅Mac.txt" "$OUT/phoenix_v52/packaging/README.txt"

echo "==> 复制完整 5.1.3 大脑 → $OUT/bundled/phoenix_v513/（与 phoenix_v52 同级，Iris 一体包）"
mkdir -p "$OUT/bundled"
if [[ -d "$BRAIN" && "$has_install" -eq 1 ]]; then
  rsync -a "$BRAIN/" "$OUT/bundled/phoenix_v513/"
else
  mkdir -p "$OUT/bundled/phoenix_v513"
  if [[ -f "$PKG/bundled/README.txt" ]]; then
    cp "$PKG/bundled/README.txt" "$OUT/bundled/"
  fi
fi

echo "==> OK: $OUT"
echo "    本目录即为「发给学员的解压根」：已含 bundled/phoenix_v513 + phoenix_v52；请整体打 zip。"
ls -la "$OUT"
if [[ -d "$OUT/bundled/phoenix_v513" ]]; then
  du -sh "$OUT/bundled/phoenix_v513" 2>/dev/null || true
fi
