# Decisions (ADR trail)

- 2026-12-08: Go over Python for memory headroom per row. (Context: 10M rows.)
- 2026-12-08: chi over fiber for stdlib compatibility.
- 2026-12-08: Postgres idempotency keys (not Redis) because durable; Redis for in-progress buffering.
- 2026-12-08: xxhash64 over SHA-256. Collisions negligible at this scale; 5x faster.
- 2026-12-08: streaming input, not full-buffer. p95 target forces it.
