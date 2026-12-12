---
name: seo-technical
description: Audits and fixes crawlability, indexing, canonicals, sitemaps, hreflang and Core Web Vitals; use when pages are missing from search or ranking drops.
category: growth
triggers: [technical seo, crawl errors, indexing, sitemap, robots.txt, canonical, core web vitals, hreflang, not indexed, redirects]
agents: [seo-playbook, speed-engineer, qa-perf-a11y-master]
---
# Technical SEO audit and fixes

Makes sure search engines can crawl, render and index the right URLs once, and that pages meet Core Web Vitals thresholds.

## When to use
- Important pages are not indexed or show the wrong URL in results.
- Traffic dropped after a migration, redesign or framework change.
- A site launches in several languages or regions.
- Search console reports crawl, redirect or duplicate-content issues.

## Steps
1. Crawl the site with a desktop crawler or your own script and export: status code, canonical, meta robots, title, H1, word count, internal inlinks, depth from home.
2. Fix status codes: every internal link should hit a 200. Replace links to 3xx with the final URL, remove or redirect 4xx, and investigate any 5xx. Use 301 for permanent moves and avoid chains longer than one hop.
3. Check `robots.txt` at the root: it must not block CSS, JS or pages you want indexed, and it should reference the sitemap:
   ```
   User-agent: *
   Disallow: /admin/
   Sitemap: https://example.com/sitemap.xml
   ```
   Remember `Disallow` stops crawling, not indexing; use `<meta name="robots" content="noindex">` on a crawlable page to keep it out.
4. Sitemaps: list only canonical, indexable 200 URLs with accurate `lastmod`. Split at 50,000 URLs or 50 MB uncompressed and use a sitemap index.
5. Canonicals: one self-referencing absolute `<link rel="canonical">` per indexable page. Parameter, sort and tracking variants point to the clean URL. Never canonicalize to a noindex or redirected URL.
6. International: add `hreflang` for every language or region version, including a self-reference and `x-default`, with return links on every page in the set.
7. Rendering: confirm main content and links exist in the rendered HTML (server-side or static rendering preferred). Use the search console URL inspection tool to view the rendered page.
8. Core Web Vitals at the 75th percentile of real users: LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less. Lab check:
   ```bash
   npx lighthouse https://example.com --only-categories=performance,seo --output=json --output-path=./lh.json
   ```
   Typical fixes: preload and size the LCP image, defer third-party scripts, reserve space for media and ads, split long JavaScript tasks.
9. Structured data: add JSON-LD matching visible content (Organization, Article, Product, BreadcrumbList) and validate it with a rich results test.
10. Re-submit sitemaps, request indexing for key fixed URLs, and annotate the date of changes for later comparison.

## Checks (done when)
- Zero internal links point to 3xx, 4xx or 5xx URLs.
- Every indexable page has one self-referencing canonical and is in the sitemap; no non-indexable URL is in it.
- hreflang sets validate with reciprocal links and `x-default`.
- Field data or lab runs meet LCP, INP and CLS thresholds on key templates.
- Key pages show as indexed in the search console within the following weeks.

## Pitfalls
- Blocking a URL in robots.txt and adding noindex: the crawler never sees the noindex. Allow crawl, then noindex.
- Staging `noindex` or a `Disallow: /` shipping to production. Add a deploy check for it.
- Migrations without a full old-to-new redirect map lose rankings; map every URL with traffic or backlinks.
- Fixing lab scores while field data stays poor; prioritize real-user metrics.
- Canonical and hreflang pointing at different URLs confuse engines; keep them consistent.
