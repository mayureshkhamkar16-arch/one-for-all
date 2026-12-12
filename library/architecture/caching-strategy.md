---
name: caching-strategy
description: Chooses cache layers, keys, expiry and invalidation for HTTP, application and database reads; use when latency or load needs cutting without serving wrong data.
category: architecture
triggers: [caching, cache invalidation, redis cache, http caching, cdn cache, cache aside, ttl, stale data, cache stampede]
agents: [speed-engineer, backend-data-master, observability-watchdog]
---
# Design a caching strategy

The right data is cached at the right layer with explicit keys, expiry and invalidation, measured hit rates, and a clear statement of how stale each item may be.

## When to use
- Read latency or database load is too high for hot, rarely changing data.
- An expensive computation or third-party call repeats with the same inputs.
- A cache already exists and users see stale or wrong data.
- Traffic spikes cause cache stampedes against the origin.

## Steps
1. List candidate reads with their request rate, cost, size and allowed staleness (for example "product price: max 60 s stale", "user permissions: never stale").
2. Pick the layer, closest to the user first:
   - Browser and CDN: HTTP `Cache-Control` for public or per-user immutable assets.
   - Application shared cache (Redis, Memcached) for computed objects.
   - In-process memory for tiny, hot, read-only data with a short TTL.
   - Database: indexes, materialised views or read replicas before adding a cache at all.
3. HTTP caching: versioned static assets get `Cache-Control: public, max-age=31536000, immutable`; API responses use `ETag` plus `If-None-Match` for 304s; personalised responses use `private` or `no-store`. Use `stale-while-revalidate` where brief staleness is acceptable.
4. Application pattern: cache-aside by default. Read cache; on miss load from the source, write to cache with a TTL, return.
5. Keys: namespace, version and every input that changes the result, for example `v3:tenant:42:product:981:locale:fr`. Always include tenant and locale where they apply.
6. Invalidation: on writes, delete the affected keys after the database commit (or publish an event that does). TTL is the safety net, not the only mechanism.
7. Stampede protection: add jitter to TTLs (for example plus or minus 10 percent), use a single-flight lock or request coalescing per key, and optionally serve stale while one worker refreshes.
8. Negative caching: cache "not found" briefly (seconds) to stop repeated misses on missing keys.
9. Size and eviction: set a memory limit and an eviction policy (for example LRU) on the cache server; never let it be a durable store.
10. Treat the cache as optional: if it is down, the app falls back to the source with timeouts and rate limits, not an error page.
11. Measure hit ratio, latency, evictions and origin load per key prefix; remove caches with low hit ratios.

## Checks (done when)
- Each cached item has a documented TTL, key format and invalidation trigger.
- Updating a record makes the next read return the new value within the stated staleness (tested).
- Keys include tenant and user scope where data is not public; a cross-tenant read test fails as expected.
- Stopping the cache server degrades latency but does not cause errors.
- Hit ratio and origin load are on a dashboard.

## Pitfalls
- Caching personalised responses publicly at a CDN: one user's data is served to another. Use `private` or vary correctly.
- Invalidating before the database commit: a concurrent read refills the old value. Invalidate after commit.
- Unbounded keys from user input (search strings) filling memory: cap, hash or skip such keys.
- Caching to hide a missing index or N+1 query: fix the query first.
- Same TTL for every key, which expires together and stampedes: add jitter.
