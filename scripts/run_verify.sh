#!/usr/bin/env bash
# 在项目根目录运行：bash scripts/run_verify.sh
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [[ ! -d .venv ]]; then
  python3 -m venv .venv
  .venv/bin/pip install -q pillow
fi

.venv/bin/python scripts/verify_labels.py
echo ""
echo "可视化输出: $ROOT/data/verify/"
echo "打开 train: open $ROOT/data/verify/train"
echo "打开 val:   open $ROOT/data/verify/val"
