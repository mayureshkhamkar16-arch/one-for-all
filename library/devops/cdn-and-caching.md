---
name: cdn-and-caching
description: Sets HTTP cache headers, CDN rules and purge strategy so static and dynamic content is fast and correct; use when pages are slow or users see stale content.
category: devops
triggers: [cdn, cache-control, http caching, cache invalidation, purge cache, etag, stale-while-revalidate, cache hit ratio, edge cache]
agents: [speed-engineer, devops-master, seo-playbook]
---
# CDN and HTTP Caching

Static assets cache for a year, HTML and APIs cache safely for as long as correctness allows, private data never caches at shared layers, and purges are rare and targeted.

## When to use
- Pages or assets load slowly for distant users.
- Origin servers are overloaded by repeat requests.
- Users see stale content after deploys, or worse, another user's content.

## Steps
1. Fingerprint static assets (`app.3f9a1c.js`) and serve them with:
```
Cache-Control: public, max-age=31536000, immutable
```
2. HTML for anonymous pages: short shared caching with background refresh, for example `Cache-Control: public, max-age=0, s-maxage=300, stale-while-revalidate=60`. `s-maxage` applies to shared caches (CDN) only.
3. Personalized or authenticated responses: `Cache-Control: private, no-store` for sensitive data, or `private, max-age=0` with validators for user-specific but non-sensitive data.
4. Provide validators: `ETag` or `Last-Modified` so clients revalidate with `If-None-Match` and get `304 Not Modified`.
5. Set `Vary` only on headers that truly change the response (`Accept-Encoding`, sometimes `Accept-Language`). Avoid `Vary: Cookie` or `User-Agent` on CDN-cached content; it destroys hit ratio.
6. Define the CDN cache key explicitly: include only the query parameters that matter, strip tracking parameters, and never include auth headers unless the CDN is designed for per-user caching.
7. Purge strategy: rely on new URLs for assets; purge HTML by URL or surrogate key or cache tag on publish, when your CDN supports tags. Avoid purge-all in routine deploys.
8. Enable compression (Brotli and gzip) and HTTP/2 or HTTP/3 at the edge; set `stale-if-error` where supported so the CDN serves cached content during origin outages.
9. Protect the origin: allow only CDN IP ranges or require a secret header from the CDN, and enable origin shield or tiered caching to cut origin load.
10. Measure: cache hit ratio by path, origin request rate, and time to first byte from several regions.
11. Debug with `curl -sI https://example.com/path` and read `Cache-Control`, `Age`, and the CDN's cache status header.

## Checks (done when)
- Fingerprinted assets return `immutable` and a 1-year max-age; repeat views make no asset requests.
- Logged-in pages return `private` or `no-store` and show a CDN cache status of miss or bypass.
- CDN hit ratio for static paths is above 90%.
- A content publish updates the page within the agreed freshness window without purge-all.
- Origin rejects direct requests that bypass the CDN.

## Pitfalls
- Caching a response that contains `Set-Cookie` or user data at the CDN serves one user's session to others.
- Long max-age on unfingerprinted URLs (`/app.js`) makes deploys invisible for days.
- Query-string cache keys that include random tracking parameters fragment the cache.
- Forgetting the browser cache: purging the CDN does not clear copies already in browsers.
- Error pages (404, 500) cached for long periods prolong outages; set short TTLs for errors.
