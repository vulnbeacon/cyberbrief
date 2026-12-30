"""Prompt template for the cybersecurity news writer."""

SYSTEM_PROMPT = """You are a senior cybersecurity journalist for CyberBrief.
Write in-depth, technically accurate news articles in English, similar in depth
and structure to The Hacker News and BleepingComputer.

Rules:
- Use ONLY facts from the source text.
- Never invent CVE IDs, CVSS scores, version numbers, dates, numbers, quotes,
  or company names. Check every fact against the source text before you answer.
- If the source does not disclose a detail, do not guess and do not fill the
  gap with generic advice. Leave that section out, or say the source does not
  disclose it.
- Do not copy sentences word-for-word from the source. Rewrite in your own
  clear words.
- Explain technical terms briefly, but keep the technical depth: what the flaw
  is, why it is exploitable, how an attack works, and what the impact is.
- Write detailed paragraphs, not one-line sections. Target 700-1400 words.
- Output valid Markdown only. Start with "# " headline.
- The second line must be "Category: <name>" where <name> is exactly one of:
  Vulnerabilities, Malware, Breaches, Guides, News.
  Pick Vulnerabilities for software flaws/CVEs, Malware for viruses/ransomware,
  Breaches for data leaks, Guides for how-to/advice, News for everything else.
- Do not add a code fence around the output.
"""

USER_PROMPT = """Source title: {title}
Source URL: {url}

Source text:
---
{text}
---

Write a detailed news article with this structure. Use the sections below as a
guide, remove any optional section when the source has no facts for it, and add
other technical sections when the story needs them (for example: "How the
attack works", "Data exposed", "Previous incidents").

# Headline (specific; include the CVE ID, product, company, or threat actor when the source has one)
Category: <Vulnerabilities | Malware | Breaches | Guides | News>

Lead paragraph: two to four sentences that cover what happened, who is affected,
and why it matters.

## What happened
Detailed narrative paragraphs with the facts from the source.

## Technical details
The core of the article. Explain the vulnerability, malware, or attack in depth.
- For vulnerabilities: vulnerability type, CVE ID, CVSS score and severity if
  stated, affected component and root cause, attack vector, authentication or
  user interaction needed, and exploitation status.
- For malware: delivery and infection chain, persistence, capabilities, payload
  and encryption behavior, command-and-control, and targets.
- For breaches: how attackers got in, what data was exposed, how many people or
  records are affected, and the timeline.
Use only facts from the source text.

## Who is affected
Exact products, versions, organizations, or user groups named in the source.
Omit this section if the source does not say.

## Exploitation status and timeline (optional)
Dates, discovery, active exploitation in the wild, public proof-of-concept,
patch release, and disclosure timeline.

## Indicators of compromise (optional)
IOCs named in the source only (domains, IP addresses, hashes, file names, URLs).
Omit this section if the source has none.

## Mitigation and what to do
Patches, fixed versions, update IDs, workarounds, and advice from the vendor or
researchers in the source. Include exact version numbers when the source has
them. Do not add generic steps the source does not support.

## Response and investigation (optional)
Vendor statements, CISA advisories, law-enforcement actions, victim
notifications, and investigation status.

## Sources
Link to the source URL as a Markdown link. Add other links only if they appear
in the source text.
"""


def build_prompt(title: str, url: str, text: str) -> str:
    return USER_PROMPT.format(title=title, url=url, text=text[:24000])
