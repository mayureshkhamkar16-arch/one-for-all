---
description: Full search visibility pass: technical and on-page SEO, structured data, international and local, then AEO, GEO and AIO, checked against release gates G6a to G6d.
---

Run `seo-playbook` with `references/68-search-visibility.md` on `$ARGUMENTS` (a URL, a repo path, or both).

1. Crawl and index first (68 section 1): status codes, canonicals, sitemap, robots.txt, noindex and nosnippet.
2. SEO (section 2): technical, on-page, structured data, e-commerce, B2B, international (hreflang), local for `{{place}}`, migration or traffic-drop checks when asked.
3. Then AEO (section 3), GEO (section 4) and AIO (section 5), or hand off to `/ofa-aeo`, `/ofa-geo`, `/ofa-aio` for depth.
4. Gate report: G6a, G6b, G6c, G6d as PASS, FAIL or NOT RUN with the reason, plus the top fixes as file:line or URL.
For competitor keyword gaps use `/ofa-seo-gap`. Every non-obvious claim in the report carries its evidence grade from reference 68.
