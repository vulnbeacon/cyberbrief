"""Generate cybersecurity news drafts with an AI API.

For each fresh feed item:
  1. Ask the AI to write a Markdown article using ONLY the source text.
  2. Fact-check: every CVE ID the AI wrote must exist in the source text.
     A mismatch marks the post as status: hold (hidden from the site).
  3. Write content/posts/<date>-<slug>.md with frontmatter.

Env vars: AI_API_KEY (required), AI_API_URL, AI_MODEL
Optional fallback: GROQ_API_KEY (or AI_FALLBACK_API_KEY), AI_FALLBACK_API_URL,
AI_FALLBACK_MODEL.
"""

import os
import re
import sys
import time
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

import requests

from fetch_news import get_new_items, mark_seen
from make_thumbnail import generate_thumbnail
from prompts import SYSTEM_PROMPT, build_prompt

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "content" / "posts"

API_URL = (os.environ.get("AI_API_URL") or "https://api.deepseek.com/chat/completions").strip().rstrip("/")


def normalize_api_url(url: str) -> str:
    """Turn a base URL into a full chat-completions URL.

    Accepts e.g. https://agentrouter.org, https://agentrouter.org/v1,
    https://api.deepseek.com or a full .../chat/completions URL.
    """
    if url.endswith("/chat/completions"):
        return url
    host = urlparse(url).netloc.lower()
    path = urlparse(url).path.rstrip("/")
    if host in ("agentrouter.org", "ps.air-outer.com") and path in ("", "/v1"):
        return f"https://{host}/v1/chat/completions"
    if host == "api.deepseek.com" and path in ("", "/v1"):
        return "https://api.deepseek.com/chat/completions"
    # Other OpenAI-compatible APIs: base URLs usually end with /v1 or /v4.
    if re.search(r"/v\d+$", path):
        return url + "/chat/completions"
    return url


API_URL = normalize_api_url(API_URL)
MODEL = (os.environ.get("AI_MODEL") or "deepseek-chat").strip()
API_KEY = os.environ.get("AI_API_KEY", "").strip()

# Optional second provider, used when the first one fails (for example when the
# free daily limit is used up). Setting GROQ_API_KEY alone is enough to enable it.
FALLBACK_API_KEY = (
    os.environ.get("AI_FALLBACK_API_KEY") or os.environ.get("GROQ_API_KEY") or ""
).strip()
FALLBACK_API_URL = (
    os.environ.get("AI_FALLBACK_API_URL")
    or ("https://api.groq.com/openai/v1/chat/completions" if FALLBACK_API_KEY else "")
).strip().rstrip("/")
FALLBACK_MODEL = (os.environ.get("AI_FALLBACK_MODEL") or "llama-3.3-70b-versatile").strip()
if FALLBACK_API_URL:
    FALLBACK_API_URL = normalize_api_url(FALLBACK_API_URL)
if FALLBACK_API_URL == API_URL and FALLBACK_MODEL == MODEL:
    FALLBACK_API_KEY = ""  # same provider twice adds nothing
_primary_off = False

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.I)
CATEGORY_RE = re.compile(r"^\s*(?:\*\*)?Category(?:\*\*)?\s*:\s*(.+?)\s*$", re.I)
CATEGORIES = ("Vulnerabilities", "Malware", "Breaches", "Guides", "News")
MAX_ITEMS = int(os.environ.get("MAX_ITEMS", "4"))
# Small pause between AI calls to stay under requests-per-minute limits.
PAUSE_SECONDS = float(os.environ.get("AI_PAUSE_SECONDS", "2"))


def pick_category(text: str) -> str:
    """Match the AI's Category line to one of the site categories. Default: News."""
    for line in text.splitlines():
        m = CATEGORY_RE.match(line)
        if m:
            value = m.group(1).strip().strip(".,;*\"'").lower()
            for name in CATEGORIES:
                if name.lower() in value:
                    return name
    return "News"


def cve_ids(text: str) -> set[str]:
    return {m.upper() for m in CVE_RE.findall(text or "")}


def call_api(api_url: str, model: str, api_key: str, messages: list[dict]) -> str:
    # Enough output room for a full 700-1400 word article.
    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": 4096,
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    # Free tiers limit requests per minute. Wait and retry on 429 / 5xx.
    for attempt in range(1, 4):
        response = requests.post(api_url, headers=headers, json=payload, timeout=180)
        if response.status_code in (429, 500, 502, 503, 504) and attempt < 3:
            wait = 20 * attempt
            print(f"[warn] AI API HTTP {response.status_code}; retry in {wait}s", file=sys.stderr)
            time.sleep(wait)
            continue
        break
    if response.status_code >= 400:
        raise RuntimeError(
            f"AI API HTTP {response.status_code} at {api_url}: {response.text[:200]}"
        )
    try:
        data = response.json()
    except ValueError as exc:
        hint = ""
        if response.text.lstrip().lower().startswith(("<!doctype", "<html")):
            hint = " | Got an HTML page: wrong URL, or this provider blocks GitHub's servers (try another API provider)."
        raise RuntimeError(
            f"AI API returned non-JSON (HTTP {response.status_code}) at {api_url}: {response.text[:200]!r}{hint}"
        ) from exc
    return data["choices"][0]["message"]["content"].strip()


def ask_ai(title: str, url: str, source_text: str) -> str:
    """Ask the main provider; if it fails and a fallback is set, use the fallback."""
    global _primary_off
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": build_prompt(title, url, source_text)},
    ]
    errors: list[str] = []

    if not _primary_off:
        try:
            return call_api(API_URL, MODEL, API_KEY, messages)
        except Exception as exc:  # noqa: BLE001
            errors.append(str(exc))
            print(f"[warn] main AI failed: {exc}", file=sys.stderr)
            # Limit/model/key errors will not fix themselves during this run,
            # so go straight to the fallback for the rest of the run.
            if FALLBACK_API_KEY and any(
                code in str(exc) for code in ("HTTP 429", "HTTP 404", "HTTP 401", "HTTP 403")
            ):
                _primary_off = True

    if FALLBACK_API_KEY:
        try:
            print(f"[warn] using fallback AI ({FALLBACK_MODEL})", file=sys.stderr)
            return call_api(FALLBACK_API_URL, FALLBACK_MODEL, FALLBACK_API_KEY, messages)
        except Exception as exc:  # noqa: BLE001
            errors.append(str(exc))
            print(f"[warn] fallback AI failed: {exc}", file=sys.stderr)

    raise RuntimeError(" | ".join(errors) or "no AI provider available")


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug[:70].rstrip("-") or "post"


def yaml_safe(text: str) -> str:
    return text.replace('"', "'").replace("\n", " ").strip()


def main() -> int:
    if not API_KEY:
        print("[error] AI_API_KEY is not set", file=sys.stderr)
        return 1

    print(f"AI endpoint: {API_URL} (model: {MODEL})")
    if FALLBACK_API_KEY:
        print(f"Fallback endpoint: {FALLBACK_API_URL} (model: {FALLBACK_MODEL})")
    POSTS_DIR.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    items = get_new_items(max_items=MAX_ITEMS, save=False)
    print(f"New feed items: {len(items)}")

    made = 0
    for idx, item in enumerate(items):
        if idx:
            time.sleep(PAUSE_SECONDS)
        try:
            article = ask_ai(item["title"], item["url"], item["text"])
        except Exception as exc:  # noqa: BLE001
            print(f"[error] AI call failed for {item['url']}: {exc}", file=sys.stderr)
            continue

        # Drop a wrapping code fence if the model added one
        article = re.sub(r"^```(?:markdown|md)?\s*\n", "", article)
        article = re.sub(r"\n```\s*$", "", article).strip()

        fake_cves = cve_ids(article) - cve_ids(item["text"]) - cve_ids(item["title"])
        status = "hold" if fake_cves else "published"
        if fake_cves:
            print(f"[hold] Unsupported CVE IDs: {sorted(fake_cves)}")

        # First line of the article is the headline. Use it as the post title.
        lines = article.splitlines()
        first_idx = next((i for i, ln in enumerate(lines) if ln.strip()), 0)
        headline = re.sub(r"^#+\s*", "", lines[first_idx].strip()).strip() if lines else item["title"]
        headline = headline or item["title"]
        category = pick_category(article)
        # Drop the headline line and the "Category: ..." line from the body.
        body = "\n".join(
            ln for i, ln in enumerate(lines) if i > first_idx and not CATEGORY_RE.match(ln)
        ).strip()

        summary = ""
        for ln in body.splitlines():
            if ln.strip() and not ln.startswith("#"):
                summary = ln.strip()
                break

        filename = f"{today}-{slugify(headline)}.md"
        path = POSTS_DIR / filename
        n = 2
        while path.exists():
            path = POSTS_DIR / f"{today}-{slugify(headline)}-{n}.md"
            n += 1

        image = None
        try:
            image = generate_thumbnail(path.stem, headline, category, summary)
        except Exception as exc:  # noqa: BLE001 - keep the post even if the image fails
            print(f"[warn] thumbnail failed for {path.name}: {exc}", file=sys.stderr)
        if image:
            print(f"[image] {image}")

        frontmatter = (
            "---\n"
            f'title: "{yaml_safe(headline)}"\n'
            f"date: {today}\n"
            f'status: {status}\n'
            f'category: {category}\n'
            f'summary: "{yaml_safe(summary)[:200]}"\n'
            + (f'image: "{image}"\n' if image else "")
            + f"source: \"{item['url']}\"\n"
            "---\n\n"
        )
        path.write_text(frontmatter + body + "\n", encoding="utf-8")
        mark_seen([item["url"]])
        print(f"[{status}] {path.name}")
        made += 1

    print(f"Done. Drafts written: {made}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
