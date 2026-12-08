# Curated mistakes: backend

Seed entries from widely reported industry practice (tag REPORTED). The master brain verifies and extends them per task. Format: references/22-master-brain.md.

- title: N+1 queries | why:  | avoid: Eager load or batch | check: Query count assertion in tests | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Missing indexes on foreign keys and filters | why:  | avoid: Index from EXPLAIN evidence | check: EXPLAIN on hot queries | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Migrations that lock large tables | why:  | avoid: Expand, backfill, contract in steps | check: Run on production-size copy | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Network calls inside open transactions | why:  | avoid: Keep transactions short, use outbox | check: Timeout test of the external call | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: No timeouts, retries without jitter, unbounded queues | why:  | avoid: Timeouts, backoff with jitter, dead-letter queues | check: Chaos test with slow dependency | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Offset pagination on large tables | why:  | avoid: Keyset pagination | check: Page 10000 stays fast | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Local-time timestamps | why:  | avoid: Store UTC, convert at the edge | check: DST boundary test | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
