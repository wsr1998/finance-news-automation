"""将抓取结果输出为 Markdown 日报。"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fetcher import NewsItem


def _group_by_category(items: list[NewsItem]) -> dict[str, list[NewsItem]]:
    groups: dict[str, list[NewsItem]] = {"global": [], "cn": []}
    for item in items:
        key = item.category if item.category in groups else "global"
        groups[key].append(item)
    return groups


def render_markdown(items: list[NewsItem], fetched_at: datetime | None = None) -> str:
    fetched_at = fetched_at or datetime.now(timezone.utc)
    groups = _group_by_category(items)

    lines: list[str] = [
        f"# 财经资讯日报",
        "",
        f"- 抓取时间（UTC）：{fetched_at.strftime('%Y-%m-%d %H:%M')}",
        f"- 资讯条数：{len(items)}",
        "",
    ]

    section_titles = {
        "cn": "## 国内财经",
        "global": "## 国际财经",
    }

    for key in ("cn", "global"):
        section_items = groups.get(key, [])
        if not section_items:
            continue
        lines.append(section_titles[key])
        lines.append("")
        for i, item in enumerate(section_items, 1):
            pub = f" · {item.published[:10]}" if item.published else ""
            lines.append(f"{i}. **[{item.title}]({item.link})**")
            lines.append(f"   - 来源：{item.source}{pub}")
            if item.summary:
                lines.append(f"   - 摘要：{item.summary}")
            lines.append("")

    if len(items) == 0:
        lines.append("_今日未抓取到资讯，请检查网络或 RSS 源配置。_")

    return "\n".join(lines).rstrip() + "\n"


def save_daily_report(
    items: list[NewsItem],
    output_dir: Path,
    fetched_at: datetime | None = None,
) -> Path:
    fetched_at = fetched_at or datetime.now(timezone.utc)
    output_dir.mkdir(parents=True, exist_ok=True)

    date_str = fetched_at.astimezone(timezone.utc).strftime("%Y-%m-%d")
    md_path = output_dir / f"{date_str}.md"
    md_path.write_text(render_markdown(items, fetched_at), encoding="utf-8")
    return md_path
