#!/usr/bin/env python3
"""每日财经资讯抓取入口。"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from fetcher import fetch_all, items_to_dicts
from reporter import save_daily_report

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "sources.yaml"
DATA_DIR = ROOT / "data"


def main() -> int:
    print("开始抓取财经资讯…")
    items = fetch_all(CONFIG)
    fetched_at = datetime.now(timezone.utc)

    md_path = save_daily_report(items, DATA_DIR, fetched_at)
    json_path = DATA_DIR / f"{fetched_at.strftime('%Y-%m-%d')}.json"
    json_path.write_text(
        json.dumps(
            {
                "fetched_at": fetched_at.isoformat(),
                "count": len(items),
                "items": items_to_dicts(items),
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print(f"完成：共 {len(items)} 条")
    print(f"  Markdown → {md_path}")
    print(f"  JSON     → {json_path}")
    return 0 if items else 1


if __name__ == "__main__":
    sys.exit(main())
