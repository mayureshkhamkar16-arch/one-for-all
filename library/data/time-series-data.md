---
name: time-series-data
description: Stores, queries, downsamples and forecasts time series data with correct timestamps, gap handling, retention and leakage-free evaluation.
category: data
triggers: [time series, timeseries database, timescaledb, sensor data, metrics storage, downsampling, forecasting, resample]
agents: [backend-data-master, observability-watchdog, ai-engineering-master]
---
# Time series data done right

Time series stored with correct timestamps and retention, aggregated efficiently, and forecast with honest, time-ordered evaluation.

## When to use
- Storing sensor, IoT, financial tick, metrics or event count data.
- Dashboards over long time ranges are slow.
- Building demand, traffic or capacity forecasts.
- Data has gaps, duplicates or irregular intervals.

## Steps
1. Timestamps: store in UTC with time zone aware types (`timestamptz` in Postgres); keep the source time zone in a column only if business logic needs local time. Record both event time and ingest time when late data is possible.
2. Schema: narrow table `(series_id, ts, value)` or one row per device and timestamp with several measures. Primary key or unique constraint on `(series_id, ts)` to stop duplicates; upsert on conflict.
3. Storage choice: Postgres with partitioning by time (or the TimescaleDB extension with hypertables and continuous aggregates), ClickHouse for very large analytical volumes, or a dedicated time series database (for example InfluxDB or Prometheus for metrics). Choose based on query patterns and scale.
4. Partition and index by time: monthly or daily partitions, BRIN indexes for append-only time columns in Postgres, and index on `(series_id, ts)`.
5. Downsample: keep raw data for a short window (for example 7 to 30 days), then roll up to minute, hour and day aggregates (min, max, avg, count, last). Use continuous aggregates or materialized views refreshed on a schedule.
6. Retention: drop old partitions instead of deleting rows; define retention per resolution.
7. Gaps and irregular data: resample to a fixed interval with explicit rules (forward fill for states, zero for counts, interpolation for smooth physical signals, leave null otherwise), and keep a flag showing which points were filled.
8. Late and out-of-order data: allow updates to recent windows and recompute affected aggregates.
9. Forecasting: start with baselines (last value, seasonal naive, moving average), then statistical models (exponential smoothing, ARIMA) or gradient boosting with lag features. Evaluate with rolling-origin (walk-forward) backtests; never shuffle time series data.
10. Metrics: MAE and MAPE (avoid MAPE near zero values; use sMAPE or MASE), plus prediction interval coverage. Compare every model against the seasonal naive baseline.

## Checks (done when)
- All timestamps are stored in UTC with time zone aware types.
- Unique constraint prevents duplicate points per series and time.
- Retention and rollups are automated and tested.
- Gap filling rules are documented and filled points are flagged.
- Forecasts beat the seasonal naive baseline in walk-forward backtests.

## Pitfalls
- Daylight saving transitions creating duplicate or missing hours when using local time.
- Random train and test splits leaking the future into training.
- Averaging pre-aggregated averages across buckets with different counts; store sums and counts.
- High cardinality series ids (per request or per user labels) exploding metrics storage.
- Deleting millions of old rows instead of dropping partitions, causing bloat and locks.
