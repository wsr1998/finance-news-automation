#!/bin/bash
# 每日财经资讯抓取（供 launchd / 手动调用）
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
mkdir -p logs

if [[ ! -d .venv ]]; then
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -q -r requirements.txt
else
  source .venv/bin/activate
fi

echo "===== $(date -u '+%Y-%m-%d %H:%M:%S UTC') =====" >> logs/daily.log
python src/main.py >> logs/daily.log 2>&1
echo "" >> logs/daily.log
