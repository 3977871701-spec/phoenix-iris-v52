#!/usr/bin/env bash
# 全栈编排：先执行 bundled/phoenix_v513（Iris 完整包必备），再装本目录 V5.2。
# 缺大脑且未设置 PHOENIX_IRIS_ALLOW_NO_BRAIN=1 时直接失败。
# 工作目录约定：本脚本位于 phoenix_v52/scripts/，上一层「桌面包根」与 phoenix_v52 平级处有 bundled/phoenix_v513/
set -euo pipefail

V52="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="$(cd "$V52/.." && pwd)"
BRAIN="$ROOT/bundled/phoenix_v513"

echo ""
echo "=== 不死鸟 Phoenix · Iris（伊里斯）— 全栈编排（大脑 + V5.2）==="
echo "桌面包根: $ROOT"
echo "V5.2 项目: $V52"
echo ""

allow="${PHOENIX_IRIS_ALLOW_NO_BRAIN:-}"
has_install=0
if [[ -f "$BRAIN/install.sh" || -f "$BRAIN/install.ps1" || -f "$BRAIN/install.bat" ]]; then
  has_install=1
fi

if [[ ! -d "$BRAIN" || "$has_install" -ne 1 ]]; then
  if [[ "$allow" == "1" ]]; then
    echo "[1/3] PHOENIX_IRIS_ALLOW_NO_BRAIN=1 — 跳过大脑（仅开发）"
  else
    echo "[1/3] FAIL: 完整 Iris 包必须含 $BRAIN 且其中有 install.sh / install.ps1 / install.bat 之一。"
    echo "     发行方打 zip 前请运行: bash \"$V52/scripts/prepare_iris_bundled_brain.sh\" <5.1.3解压根>"
    echo "     然后: bash \"$V52/scripts/verify_iris_release_bundle.sh\""
    echo "     仅克隆仓库做开发: export PHOENIX_IRIS_ALLOW_NO_BRAIN=1 后再执行本脚本。"
    exit 1
  fi
elif [[ -f "$BRAIN/install.sh" ]]; then
  echo "[1/3] 执行 5.1.3 大脑 install.sh ..."
  PHOENIX_HERMES_PREFLIGHT_READY=0
  if [[ -f "$V52/scripts/hermes_brain_preflight.py" ]]; then
    # shellcheck disable=SC1090
    eval "$(python3 "$V52/scripts/hermes_brain_preflight.py" --export-bash 2>/dev/null)" || true
  fi
  if [[ "${PHOENIX_HERMES_PREFLIGHT_READY:-0}" == "1" ]]; then
    echo "     （已检测到 Hermes config.yaml 中 model.default + model.base_url → 大脑 [6/7] 将走「与 Hermes 对齐」快速路径）"
  else
    echo "     （未检测到完整 Hermes 默认模型行 → 大脑 [6/7] 将走完整/简化问卷；属正常：冷启动或 Hermes 尚未写顶层 model）"
  fi
  (cd "$BRAIN" && bash ./install.sh)
elif [[ -f "$BRAIN/install.ps1" ]]; then
  echo "[1/3] FAIL: 大脑仅有 install.ps1，请在 Windows 用 install_full_stack.ps1 编排。" >&2
  exit 1
elif [[ -f "$BRAIN/install.bat" ]]; then
  echo "[1/3] FAIL: 大脑仅有 install.bat，请在 Windows cmd/PowerShell 下进入该目录执行或改用 install_full_stack.ps1。" >&2
  exit 1
else
  echo "[1/3] FAIL: 大脑目录异常。" >&2
  exit 1
fi

echo ""
echo "[2/3] 安装 Phoenix V5.2（末尾含 Key/路由向导）..."
echo "     （提示）若 Hermes 配置根不是默认 ~/.hermes，请在**同一终端**先 export HERMES_HOME 再跑全栈；"
echo "     否则 V5.2 会写进 ~/.hermes，而 Hermes 从工作区启动时读的是另一份 config。"
echo ""
bash "$V52/scripts/install_one_click.sh"

echo ""
echo "=== 编排结束：请重启 Hermes / gateway ==="
echo ""
echo "（说明）融合体检已在 [2/3] 一键安装末尾自动跑完；学员只需看终端里的 ✓/✗，不必再执行其它检测命令。"
echo ""
