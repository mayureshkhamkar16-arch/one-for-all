---
description: Last 30 days live research across Reddit, HN, YouTube, X, TikTok, GitHub, Product Hunt, news. Returns one cited brief; degrades gracefully when a source is unreachable.
---

Load `one-for-all`. Follow `references/26-live-research.md`.

Steps:

1. Scope the topic. Three alternate phrasings.
2. List enabled sources from env credentials. State the skipped ones.
3. Fan out in parallel. Up to 20 items per source.
4. Freshness filter: 30 days unless user overrode.
5. Normalize engagement per source.
6. Dedupe into stories.
7. Rank and write the brief at `.ofa/live/<topic>-<unix_ts>.md`.
8. Three take-aways at the end.
9. Receipt.

Rules:

- Date and link every claim.
- Never fabricate scores.
- Respect robots.txt, polite backoff.

Topic: $ARGUMENTS
