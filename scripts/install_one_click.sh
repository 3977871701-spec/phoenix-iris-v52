#!/usr/bin/env bash
# 一键安装：macOS / Linux。创建 venv、安装依赖、合并 Hermes MCP（不删 5.1.3 等已有项）。
set -euo pipefail
PKG="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PKG"

HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
export HERMES_HOME
HERMES_CONFIG="${HERMES_HOME}/config.yaml"

echo ""
echo "════════════════════════════════════════════════════════════════"
echo "  Iris / Phoenix V5.2 一键安装 · 配置将写入以下目录"
echo "  HERMES_HOME=$HERMES_HOME"
echo "  config.yaml = $HERMES_CONFIG"
echo ""
echo "  若你日常从源码/工作区启动 Hermes，配置根可能不是 ~/.hermes。"
echo "  请先 Ctrl+C 退出本脚本，在终端执行："
echo "    export HERMES_HOME='（Hermes 实际使用的、含 config.yaml 的目录）'"
echo "  再重新运行本一键安装（或仅跑 bash scripts/repair_iris_mcp_merge.sh）。"
echo "════════════════════════════════════════════════════════════════"
echo ""

if [[ -e "$HERMES_CONFIG" && ! -w "$HERMES_CONFIG" ]]; then
  echo "FAIL: 无法写入 Hermes 配置（权限不足）：$HERMES_CONFIG" >&2
  echo "     请检查：ls -l \"$HERMES_CONFIG\"；勿用 root 装完再用普通用户开 Hermes。" >&2
  exit 1
fi
if [[ -d "$HERMES_HOME" && ! -w "$HERMES_HOME" ]]; then
  echo "FAIL: Hermes 目录不可写：$HERMES_HOME" >&2
  exit 1
fi

if [[ ! -f pyproject.toml ]]; then
  echo "未找到 $PKG/pyproject.toml"
  exit 1
fi

PY="${PYTHON:-python3}"
if ! command -v "$PY" >/dev/null 2>&1; then
  echo "需要 python3（PATH 中可执行）"
  exit 1
fi

if ! "$PY" -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" 2>/dev/null; then
  echo "ERROR: phoenix-v52 requires Python 3.10+. Current: $($PY --version 2>&1)"
  echo "Step-by-step (Chinese): $PKG/packaging/Iris_Install_Python_first.txt"
  echo "Download: https://www.python.org/downloads/"
  if [[ -z "${PHOENIX_SKIP_PYTHON_DOWNLOAD_PAGE:-}" ]]; then
    if grep -qi microsoft /proc/version 2>/dev/null && command -v cmd.exe >/dev/null 2>&1; then
      cmd.exe /c start "" "https://www.python.org/downloads/" >/dev/null 2>&1 || true
    elif command -v open >/dev/null 2>&1; then
      open "https://www.python.org/downloads/" >/dev/null 2>&1 || true
    elif command -v xdg-open >/dev/null 2>&1; then
      xdg-open "https://www.python.org/downloads/" >/dev/null 2>&1 || true
    fi
  fi
  exit 1
fi

"$PY" -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install -U pip
pip install -e ".[mcp,full,desktop,dev]"

MCP_BIN="$PKG/.venv/bin/phoenix-v52-mcp"

echo ""
echo "=== Phoenix V5.2.1 安装完成 ==="
echo "MCP: $MCP_BIN"
echo ""

MERGE_PY="$PKG/scripts/merge_hermes_mcp_config.py"
if [[ -f "$MERGE_PY" ]]; then
  if python "$MERGE_PY" --mcp-bin "$MCP_BIN" --config "$HERMES_CONFIG"; then
    echo ""
    echo "已写入 mcp_servers.phoenix_v52 → ${HERMES_CONFIG}（与其它 MCP / 5.1.3 并存）。"
  else
    echo ""
    echo "FAIL: 未能合并 MCP 到 ${HERMES_CONFIG}。" >&2
    echo "     常见原因：该 YAML 根节点不是 mapping（dict）、或权限不足。" >&2
    echo "     若 Hermes 使用自定义配置目录，请先 export HERMES_HOME=你的目录 再重新运行本一键脚本。" >&2
    echo "     补救（在 phoenix_v52 目录且已存在 .venv）：bash \"$PKG/scripts/repair_iris_mcp_merge.sh\"" >&2
    exit 1
  fi
else
  echo "未找到 $MERGE_PY，请手动配置 Hermes。"
fi

# 再次覆盖皮肤为定稿无日期版（避免旧 phoenix.yaml 残留括号日期或与 Hermes 内置标题混用时的歧义）
SKIN_SRC="$PKG/packaging/phoenix_skin_Iris_no_date.yaml"
if [[ -f "$SKIN_SRC" ]]; then
  mkdir -p "$HERMES_HOME/skins"
  cp -f "$SKIN_SRC" "$HERMES_HOME/skins/phoenix.yaml"
  echo ""
  echo "已同步定稿皮肤（无日期）→ $HERMES_HOME/skins/phoenix.yaml"
fi

if [[ "${PHOENIX_SKIP_FALLBACK_PROVIDERS_FIX:-}" != "1" && -f "$PKG/scripts/fix_hermes_fallback_providers.py" ]]; then
  echo ""
  echo "=== Hermes fallback_providers（字符串列表 / 标量 → dict；可 PHOENIX_SKIP_FALLBACK_PROVIDERS_FIX=1 跳过）==="
  python "$PKG/scripts/fix_hermes_fallback_providers.py" --apply || true
fi

echo ""
echo "=== Key / 路由向导（防轮空；Ctrl+C 跳过；无人值守设 PHOENIX_SKIP_KEY_WIZARD=1）==="
if [[ "${PHOENIX_SKIP_KEY_WIZARD:-}" != "1" ]]; then
  python "$PKG/scripts/setup_keys_optional.py" || true
fi
export PHOENIX_V52_PKG="$PKG"
if [[ "${PHOENIX_SKIP_POST_INSTALL:-}" != "1" ]]; then
  if ! python "$PKG/scripts/post_install_status.py"; then
    echo "" >&2
    echo "FAIL: 安装融合体检未通过（见上方【融合关口】与 ✗ 项）。" >&2
    echo "     安装器在此终止，避免误以为已接上不死鸟 V5.2 卫星。" >&2
    echo "     若 Hermes 配置不在 $HERMES_HOME ，请 export HERMES_HOME 后重跑本脚本，或：" >&2
    echo "       bash \"$PKG/scripts/repair_iris_mcp_merge.sh\"" >&2
    echo "     排障时可临时放宽（不推荐发给学员）： PHOENIX_LOOSE_POST_INSTALL=1" >&2
    exit 1
  fi
  echo ""
  echo "════════════════════════════════════════════════════════════"
  echo "  以上为安装器自动完成的融合体检（含皮肤与 MCP 等 12 项）。"
  echo "  学员无需再打开终端跑任何「验收脚本」——装完看窗口里 ✓/✗ 即可。"
  echo "════════════════════════════════════════════════════════════"
fi

echo ""
echo "若本机尚未安装 Hermes：请先安装 Hermes；config 已写好则启动后即可识别（以 Hermes 实际行为为准）。"

if [[ "$(uname -s)" == "Darwin" ]]; then
  HINT="${HERMES_HOME}/Iris_路由使用提示.txt"
  SPEC="${HERMES_HOME}/hermes_skin_branding_SPEC.txt"
  if [[ -f "$HINT" ]]; then
    open -R "$HINT" 2>/dev/null || true
  elif [[ -f "$SPEC" ]]; then
    open -R "$SPEC" 2>/dev/null || true
  fi
fi
