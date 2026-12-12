---
name: clickhouse-analytics
description: Designs ClickHouse tables, ordering keys, partitions and materialized views for fast analytical queries over large event data.
category: data
triggers: [clickhouse, olap, analytics database, mergetree, materialized view, event analytics, columnar, order by key]
agents: [backend-data-master, speed-engineer]
---
# ClickHouse for event analytics

A ClickHouse schema where the common dashboard queries read a small fraction of the data and ingestion stays steady.

## When to use
- Event, log or metrics data in the hundreds of millions of rows or more.
- Dashboards that aggregate by time, tenant and a few dimensions.
- Postgres or MySQL analytical queries are too slow or hurt the primary.
- You need pre-aggregated rollups that update as data arrives.

## Steps
1. List the top 5 queries first. The `ORDER BY` key of the table should match their filters: low cardinality filter columns first, then time. Example: `ORDER BY (tenant_id, event_type, toStartOfHour(ts), user_id)`.
2. Create the table:
   ```sql
   CREATE TABLE events (
     tenant_id UInt32, event_type LowCardinality(String),
     ts DateTime64(3, 'UTC'), user_id UInt64, props String
   ) ENGINE = MergeTree
   PARTITION BY toYYYYMM(ts)
   ORDER BY (tenant_id, event_type, ts)
   TTL toDateTime(ts) + INTERVAL 13 MONTH;
   ```
3. Partition coarsely (month or day). Partitions are for data lifecycle (drop, TTL), not for query speed; thousands of partitions hurt.
4. Types: smallest integer that fits, `LowCardinality(String)` for columns with under about 10k distinct values, `DateTime64` with explicit UTC, avoid `Nullable` unless null has meaning.
5. Insert in batches (thousands to hundreds of thousands of rows per insert, at most about one insert per second per table) or enable `async_insert` for many small writers. Small frequent inserts create too many parts.
6. Rollups: a materialized view into an `AggregatingMergeTree` or `SummingMergeTree` target, using `-State` functions on insert and `-Merge` functions on read:
   ```sql
   SELECT tenant_id, day, uniqMerge(users) FROM daily_users GROUP BY tenant_id, day;
   ```
7. Deduplication: `ReplacingMergeTree(version)` merges eventually; queries that need exact latest state use `FINAL` or `argMax` grouping.
8. Check what a query reads: `EXPLAIN indexes = 1 SELECT ...` and `system.query_log` columns `read_rows`, `read_bytes`, `memory_usage`.
9. Add data skipping indexes (`bloom_filter`, `minmax`, `set`) only for selective filters not covered by the ordering key, then verify they skip granules.
10. Monitor `system.parts` (active parts per partition) and `system.merges`.

## Checks (done when)
- Each top query reads under a few percent of table rows per `query_log`.
- Active parts per partition stay in the low hundreds under production ingest.
- TTL and partition drop cover the retention policy.
- Rollup views return the same totals as the raw table on a sample day.
- Timestamps are stored and queried in UTC.

## Pitfalls
- Choosing `ORDER BY` by high cardinality id first kills pruning for time and tenant filters.
- Using ClickHouse for frequent single-row updates or deletes; mutations are heavy, model changes as new rows.
- Expecting `ReplacingMergeTree` to deduplicate instantly; it does so only at merge time.
- Large `JOIN`s with the big table on the right side; put the small table on the right or use dictionaries.
- Materialized views only see new inserts; backfill historical data explicitly.
