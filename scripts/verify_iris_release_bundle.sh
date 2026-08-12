#!/usr/bin/env bash
# 打 zip 前必跑：确认完整 Iris 含 5.1.3 大脑（含任一 install 入口）。
set -euo pipefail

V52="$(cd "$(dirname "$0")/.." && pwd)"
REL="$(cd "$V52/.." && pwd)"
B="$REL/bundled/phoenix_v513"

if [[ ! -d "$B" ]]; then
  echo "FAIL: 缺少目录 $B"
  echo "请先: bash \"$V52/scripts/prepare_iris_bundled_brain.sh\" <5.1.3解压根>"
  exit 1
fi

ok=0
for f in install.sh install.ps1 install.bat; do
  if [[ -f "$B/$f" ]]; then
    ok=1
    break
  fi
done

if [[ "$ok" -ne 1 ]]; then
  echo "FAIL: $B 存在但未找到 install.sh / install.ps1 / install.bat"
  echo "大脑包不完整或拷错目录；请检查后再打 zip。"
  exit 1
fi

echo "OK: Iris bundled 大脑校验通过 ($B)"
