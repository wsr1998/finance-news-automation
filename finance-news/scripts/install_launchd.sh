#!/bin/bash
# 安装 macOS 每日定时任务（工作日 8:00）
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SCRIPT="$ROOT/scripts/run_daily.sh"
LOG="$ROOT/logs/launchd.log"
PLIST_SRC="$ROOT/scripts/com.finance-news.daily.plist"
PLIST_DST="$HOME/Library/LaunchAgents/com.finance-news.daily.plist"

chmod +x "$SCRIPT"
mkdir -p "$ROOT/logs"

sed \
  -e "s|FINANCE_NEWS_SCRIPT|$SCRIPT|g" \
  -e "s|FINANCE_NEWS_LOG|$LOG|g" \
  "$PLIST_SRC" > "$PLIST_DST"

launchctl bootout "gui/$(id -u)/com.finance-news.daily" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST_DST"
launchctl enable "gui/$(id -u)/com.finance-news.daily"

echo "已安装定时任务：工作日 08:00 运行财经资讯抓取"
echo "  脚本：$SCRIPT"
echo "  日志：$ROOT/logs/daily.log"
echo "  测试：bash $SCRIPT"
