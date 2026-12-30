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
2. `scripts/fetch_news.py` pulls fresh items from 12 RSS feeds (The Hacker
   News, BleepingComputer, The Record, Krebs on Security, SecurityWeek, CISA,
   Security Affairs, Dark Reading, Hackread, Cybersecurity News, GBHackers,
   Infosecurity Magazine), scores them and picks the most trending ones. Old
   links are skipped using `seen.json`. Near-duplicate stories from different
   feeds and promo items (webinars, podcasts) are dropped.
   For the chosen items, it also fetches the full article page text when the
   site allows it, so the AI has enough technical detail. If the page blocks
   the fetch, the RSS text is used.
   The run picks up to `MAX_ITEMS` items; the value is set in `news.yml`
   (currently 4 detailed drafts per day).
3. `scripts/generate.py` asks the AI API for a detailed Markdown article
   (about 700-1400 words, with technical details) using ONLY the source text
   (prompt in `scripts/prompts.py`).
4. `scripts/make_thumbnail.py` creates an AI thumbnail for each article with
   the free Pollinations image API (no key needed) and saves it to
   `public/thumbs/<slug>.jpg`. Only the first `THUMBNAIL_AI_LIMIT` posts per run
   (currently 6) try the AI image, because the free image API allows about one
   image per 45 seconds. The rest get a branded SVG card with the headline right
   away. The site shows the category tile as the last fallback.
5. A simple fact-check compares every CVE ID in the AI output with the source
   text. If the AI wrote a CVE ID that is not in the source, the post gets
   `status: hold`.
6. The workflow opens a **pull request** with the new files.
7. You read the drafts and press **Merge**. The deploy workflow builds the site
   and publishes it to GitHub Pages.
8. `status: hold` posts are hidden from the site (they are still in the repo).

## One-time setup

### 1. Enable GitHub Pages

Repo **Settings → Pages → Build and deployment → Source: GitHub Actions**.

### 2. Add repository secrets

Repo **Settings → Secrets and variables → Actions → New repository secret**:

| Secret | Value |
|---|---|
| `AI_API_KEY` | Your AI API key |
| `AI_API_URL` | OpenAI-compatible endpoint (optional, default DeepSeek) |
| `AI_MODEL` | Model name (optional, default `deepseek-chat`); with Gemini use `gemini-3.5-flash-lite` |
| `GROQ_API_KEY` | Optional fallback. When the main provider fails or hits its daily limit, the script uses Groq (`llama-3.3-70b-versatile`) instead. |
| `POLLINATIONS_API_KEY` | Optional. Skips the free image rate limit (about 1 image per 45 s). The script waits and retries without it. |
| `TELEGRAM_BOT_TOKEN` | Telegram bot token (optional) |
| `TELEGRAM_CHAT_ID` | Your Telegram chat id (optional) |

Telegram is optional. Without it, the job just skips the message.

**About API providers:** the GitHub Actions runner must be able to reach the
API. AgentRouter (`agentrouter.org`) puts an Aliyun WAF challenge page in front
of GitHub's servers, so the script only gets HTML from it. Use a provider that
works from GitHub instead:

| Provider | `AI_API_URL` | `AI_MODEL` example |
|---|---|---|
| Google Gemini (AI Studio key) | `https://generativelanguage.googleapis.com/v1beta/openai/chat/completions` | `gemini-3.5-flash-lite` |
| Groq | `https://api.groq.com/openai/v1/chat/completions` | `llama-3.3-70b-versatile` |
| OpenRouter | `https://openrouter.ai/api/v1/chat/completions` | `deepseek/deepseek-chat-v3-0324:free` |
| DeepSeek (paid) | `https://api.deepseek.com/chat/completions` | `deepseek-chat` |

Base URLs also work: `scripts/generate.py` adds `/chat/completions` when the
URL ends with a version path like `/v1`.

Google sometimes retires a model name for new API keys. If the log shows
`This model models/... is no longer available to new users`, set `AI_MODEL` to
the model name written in that error message (or check the list at
`https://generativelanguage.googleapis.com/v1beta/models`).

**Fallback provider (optional):** get a free API key at
`https://console.groq.com/keys` and add it as the secret `GROQ_API_KEY`.
If the main provider fails or its daily limit is used up, `generate.py` switches
to `https://api.groq.com/openai/v1/chat/completions` with model
`llama-3.3-70b-versatile` for the rest of the run. You can change it with
`AI_FALLBACK_MODEL` / `AI_FALLBACK_API_URL`. Without `GROQ_API_KEY`, the script
only uses the main provider.

### 3. Run it once by hand

Repo **Actions → Fetch and draft cybersecurity news → Run workflow**.
A pull request should appear with the drafts and their thumbnails.

## Add a post by hand

Create `content/posts/2026-12-30-my-post.md`:

```md
---
title: "My post title"
date: 2026-12-30
status: published
summary: "One line that shows on the home page."
image: "/thumbs/my-post.jpg"
source: "https://example.com/original"
---

Body in Markdown.
```

Commit to `main` (or use the GitHub web editor). The site rebuilds on push.
If the post has no `image`, the card shows the category tile.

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
public/thumbs/          AI thumbnails made for the articles
src/                    Astro site (pages, layout, styles)
scripts/                News fetch + AI draft + thumbnail generator
.github/workflows/      news.yml (drafts), deploy.yml (Pages)
seen.json               Already-used feed links
```

## Costs

Only the AI API calls cost money. Hosting on GitHub Pages is free. One detailed
article roughly costs $0.01–$0.30 depending on the model. Thumbnails use a free
image service. If you later add a Pollinations API key, unlimited images are paid.
