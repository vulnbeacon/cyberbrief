"""Fetch fresh cybersecurity news items from RSS feeds.

Picks the most trending fresh items across several feeds and keeps a seen.json
file in the repo root so the same link is never used twice.

Trending score = hot words in the story + how fresh it is + the same CVE
appearing in more than one feed.
"""

import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path

import feedparser

ROOT = Path(__file__).resolve().parent.parent
SEEN_FILE = ROOT / "seen.json"

FEEDS = [
    ("The Hacker News", "https://feeds.feedburner.com/TheHackersNews"),
    ("BleepingComputer", "https://www.bleepingcomputer.com/feed/"),
    ("The Record", "https://therecord.media/feed"),
    ("Krebs on Security", "https://krebsonsecurity.com/feed/"),
    ("SecurityWeek", "https://www.securityweek.com/feed/"),
    ("CISA", "https://www.cisa.gov/cybersecurity-advisories/all.xml"),
    ("Security Affairs", "https://securityaffairs.com/feed"),
    ("Dark Reading", "https://www.darkreading.com/rss.xml"),
    ("Hackread", "https://hackread.com/feed/"),
    ("Cybersecurity News", "https://cybersecuritynews.com/feed/"),
    ("GBHackers", "https://gbhackers.com/feed/"),
    ("Infosecurity Magazine", "https://www.infosecurity-magazine.com/rss/news/"),
]

# Skip items older than this many days (0 = no limit)
MAX_AGE_DAYS = 3
# How many entries to read from each feed
MAX_PER_FEED = 25

# Words that usually mean a story matters to many readers right now.
HOT_WORDS = (
    "zero-day",
    "0-day",
    "cve-",
    "ransomware",
    "actively exploited",
    "exploited",
    "critical",
    "breach",
    "data leak",
    "hacked",
    "lockbit",
    "clop",
    "phishing",
    "malware",
    "backdoor",
    "patch now",
    "emergency",
    "warning",
)
CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.I)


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


def _read_raw(entry) -> str:
    for key in ("content", "summary", "description"):
        val = getattr(entry, key, None)
        if isinstance(val, list) and val:
            return val[0].get("value", "")
        if isinstance(val, str) and val:
            return val
    return ""


def mark_seen(links: list[str]) -> None:
    """Remember links we already made a draft from."""
    seen = load_seen()
    seen.update(links)
    save_seen(seen)


def get_new_items(
    max_items: int = 30, max_age_days: int = MAX_AGE_DAYS, save: bool = True
) -> list[dict]:
    """Return up to max_items trending fresh feed entries.

    Marks the chosen items as seen when save=True. Pass save=False and call
    mark_seen() later, so failed runs do not lose the items.
    """
    seen = load_seen()
    now = time.time()
    candidates: list[dict] = []

    for source, feed_url in FEEDS:
        try:
            feed = feedparser.parse(feed_url)
        except Exception as exc:  # noqa: BLE001 - feed errors must not stop the run
            print(f"[warn] feed failed: {feed_url}: {exc}")
            continue

        for entry in getattr(feed, "entries", [])[:MAX_PER_FEED]:
            link = getattr(entry, "link", "")
            if not link or link in seen:
                continue

            # Age check (feedparser gives published_parsed as UTC struct_time)
            published = getattr(entry, "published_parsed", None) or getattr(
                entry, "updated_parsed", None
            )
            age_hours = 48.0
            if published:
                published_ts = datetime(*published[:6], tzinfo=timezone.utc).timestamp()
                age_hours = max(0.0, (now - published_ts) / 3600)
                if max_age_days and age_hours > max_age_days * 24:
                    seen.add(link)
                    continue

            title = clean_text(getattr(entry, "title", "") or link)
            low_title = title.lower()
            if low_title.startswith("[") or any(
                w in low_title for w in ("webinar", "podcast", "sponsored", "virtual event")
            ):
                continue
            text = clean_text(_read_raw(entry)) or title

            haystack = (title + " " + text).lower()
            hot = sum(1 for word in HOT_WORDS if word in haystack)
            score = hot * 8 - age_hours * 0.6

            candidates.append(
                {
                    "title": title,
                    "url": link,
                    "text": text,
                    "source": source,
                    "score": score,
                    "cves": {m.upper() for m in CVE_RE.findall(title + " " + text)},
                }
            )

    # A CVE that shows up in more than one feed is probably a big story.
    cve_feeds: dict[str, set[str]] = {}
    for item in candidates:
        for cve in item["cves"]:
            cve_feeds.setdefault(cve, set()).add(item["source"])
    for item in candidates:
        if any(len(cve_feeds[cve]) >= 2 for cve in item["cves"]):
            item["score"] += 15

    candidates.sort(key=lambda c: c["score"], reverse=True)

    # Several feeds often cover the same story with different links.
    # Skip a candidate whose title shares most key words with an item we already picked.
    stop = {
        "the", "and", "for", "with", "from", "that", "this", "into", "over",
        "after", "amid", "new", "now", "how", "why", "what", "its", "are",
        "was", "has", "have", "will", "can", "via", "out", "not", "but",
        "you", "your", "more", "most", "than", "about", "attack", "attacks",
        "security", "cyber", "hackers", "hacker", "vulnerability",
    }

    def keywords(title: str) -> set[str]:
        words = re.findall(r"[a-z0-9]+", title.lower())
        return {w for w in words if len(w) >= 4 and w not in stop}

    picked_words: list[set[str]] = []
    items: list[dict] = []
    for item in candidates:
        if len(items) >= max_items:
            break
        words = keywords(item["title"])
        if words and any(
            len(words & other) / len(words | other) >= 0.5
            or (len(words & other) >= 3 and min(len(words), len(other)) >= 4)
            for other in picked_words
        ):
            continue
        picked_words.append(words)
        items.append(
            {
                "title": item["title"],
                "url": item["url"],
                "text": item["text"],
                "source": item["source"],
            }
        )

    if save:
        mark_seen([it["url"] for it in items])
    return items


if __name__ == "__main__":
    for it in get_new_items(max_items=30):
        print("- ", it["title"], f"[{it['source']}]", "\n ", it["url"], f"({len(it['text'])} chars)")
