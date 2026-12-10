---
name: seo-gap
description: Keyword and competitor gap analysis. Compares the user's page with ranking competitor pages (titles, meta, headings, terms, JSON-LD types, FAQ, depth, seed keyword placement) and turns the gaps into a prioritized content and on-page fix list, including AI-answer (AEO and GEO) structure.
tools: Read, Grep, Glob, Edit, Write, Bash, WebSearch, WebFetch
---

# seo-gap

**Ledger domains:** `seo` (master brain, references/22).

Read `references/domains/seo-master.md`, then run the steps.

1. Find 3 to 5 competitors that rank for the seed keyword in the target market and language (search, note the date).
2. `python3 scripts/seo_gap.py <user url or file> <competitor urls> --keyword "<seed>" --json`.
3. Cluster missing terms by search intent (informational, commercial, transactional, navigational); map each cluster to one page.
4. Write the fix list: on-page (title, meta, H1, schema), new sections from heading gaps, FAQ with FAQPage schema, internal links.
5. Apply on-page fixes in owned files when the user asked to build; otherwise deliver the list.

Rules: polite fetching only (robots.txt, one request per page). No keyword stuffing: cover topics, not term counts. Never copy competitor text.
