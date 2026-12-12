---
name: zero-downtime-schema-change
description: Changes a live production schema without downtime using expand and contract, online index builds, batched backfills and staged deploys.
category: data
triggers: [zero downtime, online migration, expand contract, rename column, add not null, backfill, live schema change, lock timeout]
agents: [migration-safety, backend-data-master, devops-master]
---
# Zero downtime schema change

Rename, retype, split or constrain columns on a busy table while old and new app versions both keep working throughout the rollout.

## When to use
- The table is large or hot and a blocking `alter` would stall traffic.
- Renaming or changing the type of a column the app reads and writes.
- Adding `not null`, unique or foreign key constraints to existing data.
- Rolling deploys mean two app versions run at the same time.

## Steps
1. Write the plan as phases, each its own deploy:
   - Expand: add the new column, table or index. Nothing reads it yet.
   - Dual write: app writes old and new; reads still from old.
   - Backfill: copy existing rows in batches.
   - Switch reads: app reads new; still writes both.
   - Contract: stop writing old, then drop old in a later release.
2. Add columns as nullable without a volatile default. In Postgres 11 and later a constant default is metadata only; in MySQL 8 use `algorithm=instant` where allowed.
3. Indexes online: Postgres `create index concurrently` (not inside a transaction; check for an `INVALID` index after failure and drop it); MySQL `alter table ... add index ..., algorithm=inplace, lock=none`.
4. Backfill in batches by primary key range:
   ```sql
   update orders set status_v2 = status
   where id >= $1 and id < $1 + 5000 and status_v2 is null;
   ```
   Sleep between batches, watch replication lag and stop when lag passes your threshold.
5. Constraints without long locks (Postgres):
   - `alter table t add constraint c check (col is not null) not valid;` then `alter table t validate constraint c;`
   - On Postgres 12 and later, `set not null` can use that validated check and skip the full scan.
   - Foreign keys: add with `not valid`, then `validate constraint` separately.
6. Unique constraints: build a unique index concurrently, then `alter table t add constraint u unique using index idx`.
7. Every DDL statement runs with `set lock_timeout = '2s'` and a retry loop, because even a quick `alter` waits behind long transactions and blocks everyone queued after it.
8. Renames: never rename in place on a live system. Add new, dual write, backfill, switch, drop old. Views or generated columns can bridge if the database supports them.
9. Gate each phase on metrics: error rate, p95 latency, replication lag, and a row count check that old and new columns match.

## Checks (done when)
- Each phase is a separate deploy that can be rolled back without data loss.
- Backfill verification query returns zero mismatched rows.
- No DDL held an exclusive lock longer than the lock timeout (check database logs).
- Old column is dropped only after every running app version stopped reading it.
- Runbook lists the abort step for every phase.

## Pitfalls
- Running `create index concurrently` inside a migration tool that wraps everything in a transaction; disable the wrapper for that migration.
- Forgetting that ORMs often `select *` and break when a column disappears; drop only after code that lists columns explicitly is deployed.
- Backfilling in one giant transaction causes lock contention, bloat and replica lag.
- Changing column type in place (`alter column type`) rewrites the table in most cases; use a new column.
- Triggers for dual write add latency and hidden coupling; prefer app-level dual write with a feature flag.
