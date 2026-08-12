#!/usr/bin/env bash
# Iris / Phoenix — 深度自检（讲师 / 售后 / CI；与 install 末尾 post_install_status 有重叠）
# 【学员路径】无需运行本脚本：一键安装结束时会自动执行 post_install_status.py（融合体检 ①～⑫）。
# 若 Hermes 配置不在默认目录：
#   export HERMES_HOME=/你的/hermes根目录
#   bash phoenix_v52/scripts/verify_student_iris_install.sh
#
# 可选：指定解压后的 phoenix_v52 根（默认同脚本所在仓库的 phoenix_v52 上级）
#   export PHOENIX_V52_PKG=/path/to/解压/phoenix_v52
set -uo pipefail

HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
export HERMES_HOME
CFG="${HERMES_HOME}/config.yaml"
SKIN="${HERMES_HOME}/skins/phoenix.yaml"
SPEC="${HERMES_HOME}/hermes_skin_branding_SPEC.txt"
HINT="${HERMES_HOME}/Iris_路由使用提示.txt"
PHOENIX_DIR="${HERMES_HOME}/phoenix"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PKG="${PHOENIX_V52_PKG:-$(cd "$SCRIPT_DIR/.." && pwd)}"
VENV_MCP="${PKG}/.venv/bin/phoenix-v52-mcp"

pass=0
fail=0
warn=0

row() {
  local st="$1"
  local name="$2"
  local detail="${3:-}"
  if [[ "$st" == OK ]]; then
    echo "  [OK]   $name"
    ((pass++)) || true
  elif [[ "$st" == WARN ]]; then
    echo "  [!!]   $name  ← $detail"
    ((warn++)) || true
  else
    echo "  [FAIL] $name  ← $detail"
    ((fail++)) || true
  fi
}

echo ""
echo "══ Iris 学员环境验收（只读）══"
echo "  HERMES_HOME     = $HERMES_HOME"
echo "  PHOENIX_V52_PKG = $PKG"
echo ""

if [[ ! -d "$HERMES_HOME" ]]; then
  row FAIL "① Hermes 用户目录存在" "无目录：请先装 Hermes 并/或运行一键安装"
else
  row OK "① Hermes 用户目录存在"
fi

if [[ ! -f "$CFG" ]]; then
  row FAIL "② config.yaml 存在" "$CFG"
else
  row OK "② config.yaml 存在"
fi

if [[ -f "$CFG" ]] && grep -qE '^\s*skin:\s*phoenix\b' "$CFG" 2>/dev/null; then
  row OK "③ display.skin = phoenix（config 顶层或缩进 skin: phoenix）"
elif [[ -f "$CFG" ]] && grep -qE 'skin:\s*phoenix\b' "$CFG" 2>/dev/null; then
  row OK "③ display.skin = phoenix（已匹配 skin: phoenix）"
else
  row FAIL "③ display.skin = phoenix" "在 $CFG 中未找到 skin: phoenix"
fi

if [[ ! -f "$SKIN" ]]; then
  row FAIL "④ 皮肤文件 skins/phoenix.yaml" "缺失：大脑 install 未跑或 HERMES_HOME 不对"
else
  if grep -qE 'Hermes[[:space:]]*[×x][[:space:]]*Phoenix|Phoenix🔥Iris|Phoenix\|Iris' "$SKIN" 2>/dev/null; then
    row OK "④ skins/phoenix.yaml 含 Iris 定稿品牌行"
  else
    row WARN "④ skins/phoenix.yaml 品牌文案" "文件在，但未匹配到 Hermes×Phoenix🔥Iris 等关键字，请打开核对 branding.agent_name"
  fi
fi

if [[ -f "$SPEC" ]]; then
  row OK "⑤ hermes_skin_branding_SPEC.txt（给人看的定稿）"
else
  row WARN "⑤ hermes_skin_branding_SPEC.txt" "可选；一键向导里才会复制到 ~/.hermes"
fi

if [[ -f "$HINT" ]]; then
  row OK "⑥ Iris_路由使用提示.txt"
else
  row WARN "⑥ Iris_路由使用提示.txt" "可选；五档向导后常见"
fi

if [[ -f "$CFG" ]] && grep -q 'phoenix_v52' "$CFG" 2>/dev/null; then
  row OK "⑦ config 中出现 mcp_servers.phoenix_v52 段名"
else
  row FAIL "⑦ MCP 段 phoenix_v52" "config 里没有 phoenix_v52，对话里不会有卫星工具"
fi

if [[ -f "$PHOENIX_DIR/doctor.py" ]]; then
  row OK "⑧ 不死鸟大脑目录 ~/.hermes/phoenix（含 doctor.py）"
else
  row FAIL "⑧ 不死鸟大脑目录 phoenix/" "未找到 $PHOENIX_DIR/doctor.py"
fi

if [[ -x "$VENV_MCP" ]]; then
  row OK "⑨ 项目 .venv/bin/phoenix-v52-mcp 可执行" "$VENV_MCP"
elif [[ -f "$VENV_MCP" ]]; then
  row OK "⑨ 项目 phoenix-v52-mcp 文件存在（chmod +x 若需）" "$VENV_MCP"
else
  row FAIL "⑨ phoenix-v52-mcp" "未找到 $VENV_MCP（请在解压出的 phoenix_v52 下先跑一键装 .venv）"
fi

# MCP command 指向的真实文件（仅 stdlib，不依赖 PyYAML）
if [[ -f "$CFG" ]]; then
  mcp_res="$(python3 <<'PY' 2>/dev/null || true
import os, re, pathlib, sys

hh = pathlib.Path(os.environ.get("HERMES_HOME", str(pathlib.Path.home() / ".hermes"))).expanduser()
cfg = hh / "config.yaml"
if not cfg.is_file():
    print("NOCONFIG")
    sys.exit(0)
t = cfg.read_text(encoding="utf-8", errors="replace")
if "phoenix_v52" not in t:
    print("NOBLOCK")
    sys.exit(0)
i = t.find("phoenix_v52")
chunk = t[i : i + 4000]
m = re.search(r"(?m)^\s*command:\s*(.+)$", chunk)
if not m:
    print("NOCMD")
    sys.exit(0)
cmd = m.group(1).strip().strip('"').strip("'")
cmd = os.path.expandvars(os.path.expanduser(cmd))
p = pathlib.Path(cmd)
print("CMD", cmd)
print("EXISTS" if p.is_file() else "MISSING")
PY
)"
  if echo "$mcp_res" | grep -q '^CMD '; then
    if echo "$mcp_res" | grep -q EXISTS; then
      row OK "⑩ MCP command 指向的可执行文件存在" "$(echo "$mcp_res" | grep '^CMD ' | sed 's/^CMD //')"
    else
      row FAIL "⑩ MCP command 指向的文件" "$(echo "$mcp_res" | grep '^CMD ' | sed 's/^CMD //')"
    fi
  elif echo "$mcp_res" | grep -q NOBLOCK; then
    row FAIL "⑩ MCP command 解析" "未找到 phoenix_v52 块"
  else
    row WARN "⑩ MCP command 解析" "未能解析 command 行（可忽略，人工打开 config 核对）"
  fi
else
  row WARN "⑩ MCP command 解析" "无 config.yaml"
fi

echo ""
echo "── 汇总：OK=$pass  WARN=$warn  FAIL=$fail ──"
if [[ -f "$PKG/scripts/post_install_status.py" ]]; then
  echo ""
  echo "可选：融合体检（①～⑩ 与安装器一致，需本机有 PyYAML / yaml）"
  echo "  export PHOENIX_V52_PKG=\"$PKG\""
  echo "  python3 \"$PKG/scripts/post_install_status.py\""
fi
echo ""

if [[ "$fail" -gt 0 ]]; then
  exit 1
fi
exit 0
