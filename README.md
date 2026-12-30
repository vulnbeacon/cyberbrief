# CyberBrief

A cybersecurity news blog built with [Astro](https://astro.build), with a daily
AI-assisted draft pipeline that opens a pull request for review.

- Site: https://vulnbeacon.github.io/cyberbrief/
- Home: latest posts
- Post page: `/posts/<file-name>/`
- RSS feed: `/rss.xml`

## How it works

1. **Every day at 04:00 UTC (09:30 IST)**, GitHub Actions runs
   `.github/workflows/news.yml`.
2. `scripts/fetch_news.py` pulls fresh items from CISA, The Hacker News and
   BleepingComputer RSS feeds. Old links are skipped using `seen.json`.
3. `scripts/generate.py` asks the AI API for a Markdown article using ONLY the
   source text (prompt in `scripts/prompts.py`).
4. A simple fact-check compares every CVE ID in the AI output with the source
   text. If the AI wrote a CVE ID that is not in the source, the post gets
   `status: hold`.
5. The workflow opens a **pull request** with the new files.
6. You read the drafts and press **Merge**. The deploy workflow builds the site
   and publishes it to GitHub Pages.
7. `status: hold` posts are hidden from the site (they are still in the repo).

## One-time setup

### 1. Enable GitHub Pages

Repo **Settings → Pages → Build and deployment → Source: GitHub Actions**.

### 2. Add repository secrets

Repo **Settings → Secrets and variables → Actions → New repository secret**:

| Secret | Value |
|---|---|
| `AI_API_KEY` | Your AI API key |
| `AI_API_URL` | API endpoint (optional, default `https://api.deepseek.com/chat/completions`) |
| `AI_MODEL` | Model name (optional, default `deepseek-chat`) |
| `TELEGRAM_BOT_TOKEN` | Telegram bot token (optional) |
| `TELEGRAM_CHAT_ID` | Your Telegram chat id (optional) |

Telegram is optional. Without it, the job just skips the message.

### 3. Run it once by hand

Repo **Actions → Fetch and draft cybersecurity news → Run workflow**.
A pull request should appear with 1–3 drafts.

## Add a post by hand

Create `content/posts/2026-12-30-my-post.md`:

```md
---
title: "My post title"
date: 2026-12-30
status: published
summary: "One line that shows on the home page."
source: "https://example.com/original"
---

Body in Markdown.
```

Commit to `main` (or use the GitHub web editor). The site rebuilds on push.

## Local development

```bash
npm install
npm run dev       # http://localhost:4321/cyberbrief/
npm run build     # output in dist/
```

Test the automation locally:

```bash
pip install feedparser requests
export AI_API_KEY="..."
python scripts/generate.py
```

## Files

```
content/posts/          Articles (.md) — the site source
src/                    Astro site (pages, layout, styles)
scripts/                News fetch + AI draft generator
.github/workflows/      news.yml (drafts), deploy.yml (Pages)
seen.json               Already-used feed links
```

## Costs

Only the AI API calls cost money. Hosting on GitHub Pages is free. One article
roughly costs $0.01–$0.30 depending on the model.
