---
name: redis-patterns
description: Uses Redis correctly for caching, rate limiting, locks, queues and sessions, with eviction, TTL and persistence settings that match the job.
category: data
triggers: [redis, cache, rate limit, distributed lock, valkey, ttl, cache stampede, redis streams]
agents: [backend-data-master, speed-engineer]
---
# Redis patterns for caching and coordination

Redis used for the jobs it is good at, with keys that expire, memory that is bounded and failure modes that degrade instead of corrupting data.

## When to use
- Adding a read-through cache in front of a slow database or API.
- Rate limiting per user, API key or IP.
- Short-lived coordination: locks, deduplication, idempotency keys, sessions.
- Lightweight queues or event logs with Redis Streams.

## Steps
1. Decide the role first. Cache only: `maxmemory` set and `maxmemory-policy allkeys-lru` (or `allkeys-lfu`), persistence optional. Source of truth for anything (sessions, queues): `noeviction`, AOF on (`appendonly yes`, `appendfsync everysec`), and a replica.
2. Key naming: `<service>:<entity>:<id>:<field>`, for example `shop:product:42:v3`. Put a version in the key so a schema change does not read old shapes.
3. Every cache key gets a TTL. Add jitter (base TTL plus random 0 to 10 percent) so keys written together do not expire together.
4. Cache-aside read:
   ```python
   v = r.get(key)
   if v is None:
       v = load_from_db(id)
       r.set(key, serialize(v), ex=ttl_with_jitter())
   ```
   On writes, update the database then delete the key; do not try to write both atomically.
5. Stampede control for hot keys: a short lock (`SET lock:key token NX PX 5000`) so one caller rebuilds while others serve stale data or wait briefly.
6. Rate limiting: fixed window with `INCR` plus `EXPIRE` on first hit, or a sliding window with a sorted set (`ZADD`, `ZREMRANGEBYSCORE`, `ZCARD`) inside a Lua script or `MULTI` so the check is atomic.
7. Locks: `SET key token NX PX ttl`, release only if the value still equals your token (compare and delete in a Lua script). Treat Redis locks as efficiency locks; for correctness also use a fencing token or a database constraint.
8. Queues: prefer Streams (`XADD`, consumer groups with `XREADGROUP`, `XACK`, and `XAUTOCLAIM` for stuck messages) over `LPUSH`/`BRPOP` when you need acknowledgement.
9. Never run `KEYS *` in production; use `SCAN` with `COUNT`. Find big keys with `redis-cli --bigkeys` or `MEMORY USAGE key`.
10. Security: require auth (ACL users with least privilege), TLS where the network is shared, and bind to private interfaces only.

## Checks (done when)
- `INFO memory` shows `maxmemory` set and the intended eviction policy.
- Every write path that creates a key also sets a TTL (grep for `set` without `ex`/`px`).
- App keeps working, slower, when Redis is down (cache path wrapped with a timeout and fallback).
- Rate limiter is atomic under a concurrency test.
- No key over a size budget (for example 1 MB) in `--bigkeys` output.

## Pitfalls
- Using an eviction policy on a Redis that also stores sessions or queues silently deletes real data.
- Caching null results without a short TTL hides newly created records; cache misses with a small TTL only.
- Large values and huge collections block the single command thread; split them.
- Client timeouts left at defaults make a slow Redis take the whole app down; set connect and command timeouts.
- Lua scripts that loop over many keys block every other client while they run.
