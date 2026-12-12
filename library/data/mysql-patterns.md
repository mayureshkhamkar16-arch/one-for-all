---
name: mysql-patterns
description: Applies reliable MySQL and InnoDB patterns for schema, indexes, transactions and replication when building or reviewing a MySQL service.
category: data
triggers: [mysql, innodb, mariadb, utf8mb4, deadlock, read replica, mysql index, on duplicate key]
agents: [backend-data-master, migration-safety]
---
# MySQL and InnoDB patterns

A MySQL schema and access layer with safe character sets, index-friendly keys, short transactions and replica-aware reads.

## When to use
- Building a new service on MySQL 8 or a compatible engine.
- Seeing deadlocks, lock wait timeouts or replication lag.
- Emoji or non-Latin text gets mangled or rejected.
- Reviewing indexes and queries for a table that grew past millions of rows.

## Steps
1. Character set: `utf8mb4` with a `utf8mb4_0900_ai_ci` (or your required) collation at server, database, table and connection level. Plain `utf8` in MySQL is 3-byte and cannot store all characters.
2. Strict mode: keep `sql_mode` including `STRICT_TRANS_TABLES`, `NO_ZERO_DATE` and `ONLY_FULL_GROUP_BY` so bad data fails loudly instead of being truncated.
3. Primary keys: InnoDB clusters rows by primary key. Use `bigint unsigned auto_increment` or a time-ordered id. Random UUIDv4 primary keys fragment the clustered index; if you need UUIDs store them as `binary(16)` with a time-ordered layout.
4. Secondary indexes include the primary key implicitly; keep the PK narrow. Order composite index columns as equality, then range, then sort.
5. Upsert:
   ```sql
   insert into stock (sku, qty) values (?, ?)
   on duplicate key update qty = qty + values(qty);
   ```
   On 8.0.20 and later prefer the row alias form (`as new ... qty = qty + new.qty`) since `values()` here is deprecated.
6. Transactions: default isolation is REPEATABLE READ with gap locks. Keep transactions short, touch rows in a consistent order, and retry on error 1213 (deadlock) with backoff.
7. Online schema change: use `algorithm=instant` or `algorithm=inplace, lock=none` where supported; otherwise use an online schema change tool. Check with a copy of the table first.
8. Replicas: send reads that can tolerate lag to replicas; read your own writes from the primary. Monitor lag (`show replica status` on 8.0.22 and later).
9. Find slow queries: enable `slow_query_log` with `long_query_time = 0.5`, and query `performance_schema.events_statements_summary_by_digest` ordered by `sum_timer_wait`.
10. Use `explain analyze` (8.0.18 and later) to see actual rows and time per step.

## Checks (done when)
- `show create table` shows `utf8mb4` for every text table.
- Strict `sql_mode` is set in config, not only per session.
- Deadlock retries exist in code and are covered by a test.
- Top 10 digests by total time use indexes per `explain`.
- Replica lag alert exists with a threshold that matches the read-after-write tolerance.

## Pitfalls
- Implicit type conversion (`where varchar_col = 123`) disables index use; match types.
- `select ... for update` on a non-indexed column locks far more rows than expected.
- Large `in (...)` lists and `offset` pagination degrade badly; use keyset pagination.
- Changing collation on a big table rewrites it; plan it as a migration with a maintenance budget.
- `auto_increment` values are not gap-free; never use them as invoice numbers that must be sequential.
