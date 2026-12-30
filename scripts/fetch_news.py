"""Fetch fresh cybersecurity news items from RSS feeds.

Keeps a seen.json file in the repo root so the same link is never used twice.
"""

import json
import re
from pathlib import Path

import feedparser

ROOT = Path(__file__).resolve().parent.parent
SEEN_FILE = ROOT / "seen.json"

FEEDS = [
    "https://www.cisa.gov/cybersecurity-advisories/all.xml",
    "https://feeds.feedburner.com/TheHackersNews",
    "https://www.bleepingcomputer.com/feed/",
]

# Skip items older than this many days (0 = no limit)
MAX_AGE_DAYS = 4


def load_seen() -> set[str]:
    if SEEN_FILE.exists():
        try:
            return set(json.loads(SEEN_FILE.read_text()))
        except (ValueError, OSError):
            return set()
    return set()


def save_seen(seen: set[str]) -> None:
    seen_list = sorted(seen)
    # Keep the file small: remember the last 2000 links
    SEEN_FILE.write_text(json.dumps(seen_list[-2000:], indent=0))


def clean_text(html: str) -> str:
    text = re.sub(r"<script.*?</script>", " ", html, flags=re.S | re.I)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def get_new_items(max_items: int = 3, max_age_days: int = MAX_AGE_DAYS) -> list[dict]:
    """Return up to max_items fresh feed entries. Marks them as seen."""
    import time
    from datetime import datetime, timezone

    seen = load_seen()
    now = time.time()
    items: list[dict] = []

    for feed_url in FEEDS:
        if len(items) >= max_items:
            break
        try:
            feed = feedparser.parse(feed_url)
        except Exception as exc:  # noqa: BLE001 - feed errors must not stop the run
            print(f"[warn] feed failed: {feed_url}: {exc}")
            continue

        for entry in getattr(feed, "entries", []):
            if len(items) >= max_items:
                break
            link = getattr(entry, "link", "")
            if not link or link in seen:
                continue

            # Age check (feedparser gives published_parsed as UTC struct_time)
            published = getattr(entry, "published_parsed", None) or getattr(
                entry, "updated_parsed", None
            )
            if max_age_days and published:
                published_ts = datetime(*published[:6], tzinfo=timezone.utc).timestamp()
                if now - published_ts > max_age_days * 86400:
                    seen.add(link)
                    continue

            raw = ""
            for key in ("content", "summary", "description"):
                val = getattr(entry, key, None)
                if isinstance(val, list) and val:
                    raw = val[0].get("value", "")
                    break
                if isinstance(val, str) and val:
                    raw = val
                    break

            items.append(
                {
                    "title": clean_text(getattr(entry, "title", "") or link),
                    "url": link,
                    "text": clean_text(raw) or clean_text(getattr(entry, "title", "")),
                }
            )
            seen.add(link)

    save_seen(seen)
    return items


if __name__ == "__main__":
    for it in get_new_items(max_items=3):
        print("-", it["title"], "\n ", it["url"], f"({len(it['text'])} chars)")
