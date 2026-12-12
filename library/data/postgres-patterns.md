---
name: postgres-patterns
description: Applies proven PostgreSQL schema, indexing, locking and connection patterns when building or reviewing a Postgres-backed service.
category: data
triggers: [postgres, postgresql, pg schema, jsonb, upsert, connection pool, row level security, pg index]
agents: [backend-data-master, migration-safety]
---
# PostgreSQL patterns for application databases

A Postgres schema and access layer that stays correct under concurrency, uses the right index for each query and does not exhaust connections.

## When to use
- Designing tables, keys and constraints for a new service on Postgres.
- Reviewing data access code that does upserts, queues, counters or multi-tenant reads.
- Connection errors such as "too many clients" or "remaining connection slots are reserved".
- Deciding between a relational column and a `jsonb` field.

## Steps
1. Keys: use `bigint generated always as identity` for internal ids, or `uuid` (UUIDv7 where your version or extension supports it) when ids are exposed or generated client side. Never expose sequential ids in public URLs if enumeration matters.
2. Types: `timestamptz` for every timestamp, `numeric(p,s)` or integer minor units for money, `text` with a `check` constraint instead of `varchar(n)` when you only need a limit.
3. Constraints in the database, not only in code: `not null`, `unique`, `check`, and foreign keys with an explicit `on delete` rule. Index every foreign key column you join or cascade on.
4. Idempotent writes with upsert:
   ```sql
   insert into account_balance (account_id, amount)
   values ($1, $2)
   on conflict (account_id) do update
     set amount = account_balance.amount + excluded.amount;
   ```
5. Job queues: claim work with `select ... for update skip locked limit 10` inside a short transaction so workers never block each other.
6. Indexes by query shape: B-tree for equality and range, composite with equality columns first, partial (`where deleted_at is null`) for hot subsets, GIN for `jsonb` containment and full text, BRIN for huge append-only time columns.
7. `jsonb`: keep it for sparse or schemaless attributes; promote any field you filter, join or aggregate on to a real column.
8. Multi-tenant isolation: add `tenant_id` to every tenant table and composite indexes leading with it; enable row level security with `alter table t enable row level security` and a policy using `current_setting('app.tenant_id')` set per transaction.
9. Connections: put PgBouncer (transaction pooling) or your platform pooler in front; size app pools so total connections stay below `max_connections` minus a reserve. In transaction pooling avoid session state such as `set` without `local`, advisory session locks and long-lived prepared statements unless your pooler supports them.
10. Set guards per role: `statement_timeout`, `lock_timeout` and `idle_in_transaction_session_timeout` so one bad query cannot hold locks forever.

## Checks (done when)
- Every foreign key column has an index, verified with a catalog query on `pg_constraint` and `pg_index`.
- All timestamps are `timestamptz`; no float columns hold money.
- `explain (analyze, buffers)` on the top 10 queries shows index use where expected.
- Peak connection count stays under 80 percent of `max_connections` in load tests.
- Timeouts are set for the application role (`alter role app set statement_timeout = '5s'`).

## Pitfalls
- Read-modify-write in application code (select then update) loses updates; use a single `update ... set x = x + 1` or `select ... for update`.
- `count(*)` on large tables for pagination totals is slow; use keyset pagination and estimated counts.
- Long transactions block vacuum and cause bloat; keep transactions short and never wait on network calls inside them.
- Over-indexing slows writes; drop indexes with zero scans in `pg_stat_user_indexes` after a full business cycle.
- RLS policies are bypassed by table owners and superusers; connect the app as a non-owner role.
