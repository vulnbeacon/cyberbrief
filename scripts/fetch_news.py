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
from html.parser import HTMLParser
from pathlib import Path

import feedparser
import requests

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
# Limit for the full article page text used as AI source
FULLTEXT_CHARS = 24000
BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
)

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


class _ArticleTextParser(HTMLParser):
    """Collect readable paragraph blocks from an HTML page."""

    SKIP = {
        "script", "style", "nav", "header", "footer", "aside", "form",
        "noscript", "svg", "figure", "iframe", "button", "select",
    }
    BLOCK = {"p", "h1", "h2", "h3", "h4", "li", "blockquote", "pre", "br", "tr"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.buf: list[str] = []
        self.blocks: list[str] = []

    def flush(self) -> None:
        text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        self.buf = []
        if len(text) >= 30:
            self.blocks.append(text)

    def handle_starttag(self, tag, attrs) -> None:
        if tag in self.SKIP:
            self.skip += 1
        elif tag in self.BLOCK and not self.skip:
            self.flush()

    def handle_endtag(self, tag) -> None:
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag in self.BLOCK and not self.skip:
            self.flush()

    def handle_data(self, data) -> None:
        if not self.skip:
            self.buf.append(data)


def extract_article_text(html: str) -> str:
    parser = _ArticleTextParser()
    try:
        parser.feed(html)
        parser.close()
    except Exception:  # noqa: BLE001 - broken HTML must not stop the run
        pass
    parser.flush()
    return "\n\n".join(parser.blocks)


def fetch_full_text(url: str) -> str:
    """Fetch the article page and return its readable text. Empty string on failure."""
    try:
        response = requests.get(
            url,
            headers={"User-Agent": BROWSER_UA, "Accept": "text/html,application/xhtml+xml"},
            timeout=20,
        )
        if response.status_code != 200:
            return ""
        if "html" not in response.headers.get("Content-Type", "").lower():
            return ""
        return extract_article_text(response.text)[:FULLTEXT_CHARS]
    except Exception as exc:  # noqa: BLE001 - keep the RSS text as fallback
        print(f"[warn] full text fetch failed: {url}: {exc}")
        return ""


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
    max_items: int = 4, max_age_days: int = MAX_AGE_DAYS, save: bool = True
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

    # RSS feeds often carry only a summary. For the chosen items, fetch the full
    # article page so the AI has enough technical detail to write a full article.
    for item in items:
        full = fetch_full_text(item["url"])
        if len(full) > len(item["text"]) + 200:
            item["text"] = full

    if save:
        mark_seen([it["url"] for it in items])
    return items


if __name__ == "__main__":
    for it in get_new_items(max_items=4):
        print("- ", it["title"], f"[{it['source']}]", "\n ", it["url"], f"({len(it['text'])} chars)")
