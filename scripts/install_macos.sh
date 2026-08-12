#!/usr/bin/env bash
# 等同于 scripts/install_one_click.sh（保留旧路径供文档引用）
set -euo pipefail
PKG="$(cd "$(dirname "$0")/.." && pwd)"
exec "$PKG/scripts/install_one_click.sh"
