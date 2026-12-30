"""Create a thumbnail image for each post.

1. First try the free Pollinations image API (AI image, no key needed).
   The free tier allows about one image every 45 seconds, so the script waits
   and retries when it is rate limited. Set POLLINATIONS_API_KEY to skip the
   free rate limit.
2. If the AI image still fails, make a clean branded SVG card with the headline,
   so every post has a thumbnail. The site also has a tile fallback.

The file is saved to public/thumbs/<slug>.(jpg|svg) and its site path is returned.
"""

import hashlib
import html
import os
import re
import time
import urllib.parse
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
THUMBS_DIR = ROOT / "public" / "thumbs"
API_URL = "https://image.pollinations.ai/prompt/"
API_KEY = os.environ.get("POLLINATIONS_API_KEY", "")
WIDTH, HEIGHT = 1200, 675
MIN_BYTES = 15000
MAX_ATTEMPTS = 2
# How many posts per run may try the AI image. The rest get a fast SVG card.
AI_LIMIT = int(os.environ.get("THUMBNAIL_AI_LIMIT", "6"))
_ai_done = 0
_ai_off = False

STYLE = (
    "Editorial digital illustration for a cybersecurity news site, clean modern "
    "3D style, dark navy background, electric blue and white accents, dramatic "
    "soft lighting, high detail. No text, no letters, no logos, no watermark."
)

# Accent colour for the fallback card, per site category.
TONES = {
    "Vulnerabilities": "#f97316",
    "Malware": "#8b5cf6",
    "Breaches": "#14b8a6",
    "Guides": "#3b82f6",
    "News": "#64748b",
}


def build_prompt(title: str, category: str, summary: str = "") -> str:
    topic = re.sub(r"\s+", " ", f"{title}. {summary or ''}").strip()[:300]
    return f"Cybersecurity news illustration about: {topic}. Category: {category}. {STYLE}"


def _wrap(text: str, max_chars: int = 28, max_lines: int = 3) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        if len(cur) + len(word) + 1 <= max_chars:
            cur = (cur + " " + word).strip()
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][: max_chars - 1].rstrip() + "…"
    return lines or ["CyberBrief"]


def make_svg_thumbnail(slug: str, title: str, category: str) -> str:
    """Write a branded dark SVG card to public/thumbs/<slug>.svg and return its path."""
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"{slug}.svg"
    tone = TONES.get(category, "#1d4ed8")
    cat_label = html.escape(category.upper())
    lines = _wrap(html.unescape(title))
    line_svg = "\n".join(
        f'<text x="70" y="{250 + i * 84}" font-family="Arial, Helvetica, sans-serif" '
        f'font-weight="700" font-size="62" fill="#f8fafc">{html.escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
<defs>
<pattern id="grid" width="44" height="44" patternUnits="userSpaceOnUse">
<path d="M44 0H0V44" fill="none" stroke="#ffffff" stroke-opacity="0.06" stroke-width="1"/>
</pattern>
<radialGradient id="glow" cx="88%" cy="12%" r="75%">
<stop offset="0" stop-color="{tone}" stop-opacity="0.38"/>
<stop offset="1" stop-color="{tone}" stop-opacity="0"/>
</radialGradient>
</defs>
<rect width="{WIDTH}" height="{HEIGHT}" fill="#0f172a"/>
<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#grid)"/>
<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#glow)"/>
<rect width="{WIDTH}" height="10" fill="{tone}"/>
<text x="70" y="130" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="26" letter-spacing="5" fill="{tone}">{cat_label}</text>
<rect x="70" y="150" width="110" height="4" fill="{tone}"/>
{line_svg}
<text x="70" y="612" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="28" fill="#cbd5e1">Cyber<tspan fill="{tone}">Brief</tspan></text>
<text x="{WIDTH - 70}" y="612" text-anchor="end" font-family="Arial, Helvetica, sans-serif" font-size="22" fill="#64748b">Security news, made simple</text>
</svg>
'''
    (THUMBS_DIR / filename).write_text(svg, encoding="utf-8")
    return f"/thumbs/{filename}"


def generate_thumbnail(slug: str, title: str, category: str, summary: str = "") -> str:
    """Return a thumbnail path for the post. Tries AI image first, then an SVG card."""
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    jpg = THUMBS_DIR / f"{slug}.jpg"
    svg = THUMBS_DIR / f"{slug}.svg"
    if jpg.exists() and jpg.stat().st_size > MIN_BYTES:
        return f"/thumbs/{slug}.jpg"
    if svg.exists() and svg.stat().st_size > 500:
        return f"/thumbs/{slug}.svg"

    global _ai_done, _ai_off
    if _ai_off or _ai_done >= AI_LIMIT:
        return make_svg_thumbnail(slug, title, category)
    _ai_done += 1

    prompt = build_prompt(title, category, summary)
    seed = int(hashlib.sha256(slug.encode()).hexdigest()[:8], 16) % 1000000
    params = {"width": WIDTH, "height": HEIGHT, "nologo": "true", "seed": seed}
    headers = {"User-Agent": "CyberBriefBot/1.0"}
    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"

    url = API_URL + urllib.parse.quote(prompt, safe="")
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            res = requests.get(url, params=params, headers=headers, timeout=150)
        except Exception as exc:  # noqa: BLE001 - image errors must not stop the run
            print(f"[warn] thumbnail request failed: {exc}")
            if attempt < MAX_ATTEMPTS:
                time.sleep(10)
            continue

        ctype = res.headers.get("content-type", "")
        if res.status_code == 200 and ctype.startswith("image/") and len(res.content) > MIN_BYTES:
            jpg.write_bytes(res.content)
            return f"/thumbs/{slug}.jpg"

        # Free tier rate limit: wait the time the API asks for, then retry.
        wait = 50
        m = re.search(r"after (\d+)s", res.text or "")
        if m:
            wait = min(120, int(m.group(1)) + 5)
        print(f"[warn] thumbnail attempt {attempt} failed ({res.status_code}); retry in {wait}s")
        if attempt < MAX_ATTEMPTS:
            time.sleep(wait)

    # Stop trying the AI image for the rest of this run, so 30 posts stay quick.
    _ai_off = True
    print("[warn] AI image failed, using branded SVG card")
    return make_svg_thumbnail(slug, title, category)


if __name__ == "__main__":
    import sys

    title = " ".join(sys.argv[1:]) or "Cybersecurity news"
    print(generate_thumbnail("test-thumb", title, "News"))
