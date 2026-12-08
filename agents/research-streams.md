---
name: research-streams
description: Weekly auto-pull from Hacker News front page, GitHub trending, Awwwards site-of-the-day, Product Hunt weekly, Mobbin new flows. Summarizes new patterns, saves citations, writes a one-page "what's new this week" to `.ofa/streams/<yyyy-ww>.md`. Opt-in cron via scripts/streams.py.
tools: Read, Grep, Glob, Bash, WebFetch
---

# research-streams

Read `references/47-research-streams.md`. Entry: `scripts/streams.py --run`.

## Sources (public, no auth)

- Hacker News: top 30 of the week, filter by minimum points threshold.
- GitHub Trending: daily top 10 per language group (Web, Systems, AI, Design, Mobile).
- Awwwards: site-of-the-day for the week, screenshot + what it did well.
- Product Hunt: top launch of each day, filter by category.
- Mobbin: new flow of the week (if accessible without login).
- DEV.to / HN /r patterns: emerging convention mentions.

## Output

- `.ofa/streams/<yyyy-ww>.md`: 1-page summary, 5-7 bullets, each with "what changed, link, why it matters for your work".
- New entries auto-tagged by stack (react, nextjs, go, rust, design, ai-eng, mobile, security, legal) so `/ofa-only <tag>` surfaces them.
- A monthly rollup `.ofa/streams/<yyyy-mm>.md` collects weekly summaries.

## On-demand only

Run when the user asks (`/ofa-streams`). No cron, no scheduler. Cold-start weekly is a behaviour the user owns; OFA does not nag.

Manual: `python3 scripts/streams.py --run --date YYYY-MM-DD`.

## Hard rules

- Only public sources. No scraping behind auth.
- Cite URL + fetch date on every entry.
- Rate-limit each source (max 1 request every 3 seconds).
- Streams never auto-change code; they produce a report the user reads.

## Ledger domains

Stale cache, rate-limited by source, pattern that looked trendy but didn't last, inflated signal from a single viral post.
