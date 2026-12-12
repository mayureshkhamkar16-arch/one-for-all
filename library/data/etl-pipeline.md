---
name: etl-pipeline
description: Builds an idempotent, observable ETL or ELT pipeline that extracts, loads and transforms data on a schedule with backfills and alerts.
category: data
triggers: [etl, elt, data pipeline, airflow, dbt, ingestion, batch job, backfill, data warehouse load]
agents: [backend-data-master, observability-watchdog, devops-master]
---
# Idempotent ETL and ELT pipelines

A pipeline that can rerun any day safely, loads only what changed, and tells you when data is late or wrong.

## When to use
- Moving data from apps, APIs or files into a warehouse or lake.
- Replacing fragile cron scripts with a scheduled, monitored pipeline.
- Building transformations that analysts depend on.
- Backfilling history after a bug or a new source.

## Steps
1. Write the contract per source: owner, fields and types, update frequency, primary key, how deletes appear, and the freshness target (for example "orders available by 06:00 UTC").
2. Prefer ELT: land raw data first (append-only, partitioned by load date), then transform inside the warehouse with SQL (dbt or plain scheduled SQL). Raw data lets you reprocess without re-extracting.
3. Extract incrementally with a watermark (`updated_at > last_watermark - overlap`) or change data capture. Use an overlap window and dedupe on the key to catch late updates.
4. Make every task idempotent: a run for a given interval overwrites that interval's partition, or merges on primary key. Never plain `insert` that duplicates on retry.
   ```sql
   merge into dim_customer t using stg_customer s on t.customer_id = s.customer_id
   when matched then update set name = s.name, updated_at = s.updated_at
   when not matched then insert (customer_id, name, updated_at) values (s.customer_id, s.name, s.updated_at);
   ```
5. Parameterize runs by logical interval (the date being processed), not by wall clock now, so backfills are just runs for past dates.
6. Orchestrate with dependencies and retries (Airflow, Dagster, Prefect, or your cloud scheduler): retries with backoff for transient errors, no retry for schema errors.
7. Add data tests at each layer: not null and unique keys, accepted values, row count within an expected range, freshness. In dbt use `tests:` with `unique`, `not_null` and source `freshness`.
8. Handle schema drift: detect new or missing columns in raw data, alert, and fail transformations that depend on removed fields.
9. Secrets from a secret manager or env (`<WAREHOUSE_PASSWORD>`), never in DAG code. Use a least-privilege service account per pipeline.
10. Observe: emit run duration, rows in and out, and freshness lag; alert the owner channel on failure or missed freshness.

## Checks (done when)
- Running the same interval twice produces identical row counts and no duplicates.
- A backfill for 30 past days runs with one command and parameters.
- Key data tests run every load and block downstream models on failure.
- Freshness alert fires in a test where the source is stopped.
- Raw landing data is retained for the agreed period for reprocessing.

## Pitfalls
- Using `now()` inside transforms makes reruns produce different results.
- Watermarks without overlap miss rows updated during the extract window.
- Hard deletes in the source are invisible to `updated_at` extracts; use CDC, tombstones or periodic full key reconciliation.
- One giant DAG task that does everything cannot be retried or backfilled partially.
- Silent type coercion (strings to numbers, time zones) corrupts metrics; cast explicitly and store UTC.
