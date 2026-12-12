---
name: sql-analytics-queries
description: Writes correct, readable analytical SQL with CTEs, window functions, deduplication and date handling, and verifies results before sharing.
category: data
triggers: [sql query, analytics sql, window function, cte, group by, running total, dedupe, top n per group]
agents: [backend-data-master, dsa-coach]
---
# Analytical SQL that is right the first time

Queries that compute the intended metric at the intended grain, are easy to review and are checked against known totals.

## When to use
- Answering a business question from warehouse or database tables.
- Building metrics for a dashboard or report.
- Reviewing someone else's analytical query.
- Results look off and you need to find the join or grain error.

## Steps
1. State the question and the output grain in a comment: "one row per country per week, count of first-time buyers".
2. Build with CTEs, one step per CTE, each with a clear name (`orders_clean`, `first_orders`, `weekly`). Check row counts after each step while developing.
3. Deduplicate explicitly with a window:
   ```sql
   with ranked as (
     select *, row_number() over (partition by order_id order by updated_at desc) as rn
     from raw_orders
   )
   select * from ranked where rn = 1;
   ```
4. Joins: know the cardinality of each join before writing it. Joining two one-to-many tables to the same parent multiplies rows; aggregate each child to the parent grain first, then join.
5. Window functions for common patterns: running total `sum(x) over (order by day)`, top N per group with `row_number()` partitioned by group, period over period with `lag(x) over (partition by k order by period)`.
6. Dates: store and compute in UTC, convert to the reporting time zone once, in a named step. Truncate with `date_trunc('week', ts)` (Postgres, Snowflake, DuckDB) or the dialect's equivalent, and state the week start.
7. Ratios: compute numerator and denominator at the same grain and filters, divide in the final step, guard division by zero with `nullif(denominator, 0)`, and cast to decimal to avoid integer division.
8. Nulls: `count(col)` skips nulls while `count(*)` does not; `not in` with a null in the subquery returns no rows, so use `not exists`.
9. Filter test and internal accounts in one shared CTE or view so every query excludes them the same way.
10. Verify: compare totals with an independent source (billing, a simpler query), spot check 3 individual rows end to end, and check edge periods (first and last day, time zone boundaries).

## Checks (done when)
- Output grain is stated and the final query has a unique key at that grain (verified with a `group by ... having count(*) > 1` returning nothing).
- Totals reconcile with an independent source within tolerance.
- No join fan-out: row counts before and after each join are as expected.
- Time zone and week start are stated in the result.
- Query is parameterized or uses placeholders, never string-built from user input.

## Pitfalls
- `select distinct` used to hide join duplication instead of fixing the join.
- Filtering a left-joined table in `where` turns it into an inner join; put the condition in `on`.
- Averaging averages across groups of different sizes; recompute from sums and counts.
- Using `between` on timestamps includes the end boundary; use `>= start and < end`.
- Integer division silently returning 0 for rates.
