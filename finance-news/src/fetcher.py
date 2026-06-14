"""从 RSS 源抓取财经资讯。"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import feedparser
import requests
import yaml
from dateutil import parser as date_parser


@dataclass
class NewsItem:
    title: str
    link: str
    source: str
    category: str
    lang: str
    published: str | None
    summary: str | None

    @property
    def id(self) -> str:
        raw = f"{self.source}|{self.link}|{self.title}"
        return hashlib.sha256(raw.encode()).hexdigest()[:16]


def load_config(config_path: Path) -> dict[str, Any]:
    with config_path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def _parse_published(entry: dict[str, Any]) -> str | None:
    for key in ("published", "updated", "created"):
        value = entry.get(key)
        if not value:
            continue
        try:
            dt = date_parser.parse(value)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(timezone.utc).isoformat()
        except (ValueError, TypeError):
            continue
    return None


def _clean_summary(entry: dict[str, Any]) -> str | None:
    summary = entry.get("summary") or entry.get("description")
    if not summary:
        return None
    # 去掉简单 HTML 标签
    text = (
        summary.replace("<br>", "\n")
        .replace("<br/>", "\n")
        .replace("<br />", "\n")
    )
    while "<" in text and ">" in text:
        start = text.find("<")
        end = text.find(">", start)
        if end == -1:
            break
        text = text[:start] + text[end + 1 :]
    return " ".join(text.split())[:500] or None


def fetch_source(
    source: dict[str, Any],
    settings: dict[str, Any],
) -> list[NewsItem]:
    headers = {"User-Agent": settings.get("user_agent", "FinanceNewsBot/1.0")}
    timeout = settings.get("request_timeout_sec", 15)
    max_items = settings.get("max_items_per_source", 15)

    # 先拉取原始 XML，避免部分源对 feedparser 直连不友好
    resp = requests.get(source["url"], headers=headers, timeout=timeout)
    resp.raise_for_status()
    feed = feedparser.parse(resp.content)

    items: list[NewsItem] = []
    for entry in feed.entries[:max_items]:
        link = entry.get("link") or ""
        title = (entry.get("title") or "").strip()
        if not title or not link:
            continue
        items.append(
            NewsItem(
                title=title,
                link=link,
                source=source["name"],
                category=source.get("category", "global"),
                lang=source.get("lang", "en"),
                published=_parse_published(entry),
                summary=_clean_summary(entry),
            )
        )
    return items


def fetch_all(config_path: Path) -> list[NewsItem]:
    config = load_config(config_path)
    settings = config.get("settings", {})
    all_items: list[NewsItem] = []
    errors: list[str] = []

    for source in config.get("sources", []):
        try:
            all_items.extend(fetch_source(source, settings))
        except Exception as exc:  # noqa: BLE001 — 单源失败不阻断整体
            errors.append(f"{source['name']}: {exc}")

    # 按发布时间倒序（无时间的放后面）
    all_items.sort(
        key=lambda x: x.published or "1970-01-01T00:00:00+00:00",
        reverse=True,
    )

    if errors:
        print("部分源抓取失败：")
        for err in errors:
            print(f"  - {err}")

    return all_items


def items_to_dicts(items: list[NewsItem]) -> list[dict[str, Any]]:
    return [asdict(item) for item in items]
