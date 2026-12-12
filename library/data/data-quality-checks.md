---
name: data-quality-checks
description: Adds automated data quality checks for freshness, volume, schema, uniqueness, validity and reconciliation to pipelines, with owners and alerts.
category: data
triggers: [data quality, data validation, data tests, great expectations, dbt tests, freshness check, data contract, anomaly detection]
agents: [backend-data-master, observability-watchdog, qa-jury]
---
# Automated data quality checks

Pipelines that stop or alert when data is late, missing, duplicated, malformed or inconsistent, before anyone builds decisions on it.

## When to use
- Dashboards or models broke because upstream data changed.
- Adding a new source to a warehouse or lake.
- Defining a data contract between a producing team and consumers.
- Stakeholders no longer trust a key metric.

## Steps
1. Pick the critical tables first: those feeding revenue reporting, customer-facing features or models. Name an owner for each.
2. Define checks in six groups:
   - Freshness: latest timestamp within the expected delay (for example under 2 hours).
   - Volume: row count within an expected band compared to the same weekday history.
   - Schema: expected columns and types present; alert on added, removed or changed columns.
   - Uniqueness and completeness: primary key unique, required fields not null.
   - Validity: accepted values for enums, ranges (amount at least 0), formats (country codes, currency codes), referential integrity to dimensions.
   - Reconciliation: totals match a source of truth (billing system, ledger) within a tolerance.
3. Implement with the tools you have: dbt tests (`unique`, `not_null`, `accepted_values`, `relationships`, source `freshness`), Great Expectations or Soda checks, or plain SQL assertions that return failing rows.
   ```sql
   select order_id, count(*) from orders group by order_id having count(*) > 1;
   ```
4. Severity: blocking checks stop downstream jobs (duplicate keys in a fact table); warning checks alert but continue (small volume dips).
5. Run checks in the pipeline right after each load, not only nightly, and store results with run id, table, check, failing row count and sample keys.
6. Alert the owner channel with the failing check, impact and a link to failing rows. Avoid alert floods by grouping and setting sensible thresholds.
7. Data contracts: for important sources, agree on schema, semantics, freshness and change process with the producing team, and enforce the schema in CI on the producer side where possible.
8. Anomaly detection on key metrics (seasonal baselines) catches issues fixed rules miss; review alerts weekly to tune thresholds.
9. Track quality over time: pass rate per table, time to detect, time to resolve, and incidents caused by data issues.

## Checks (done when)
- Each critical table has an owner and checks covering all six groups that apply.
- Blocking checks stop downstream jobs in a test where bad data is injected.
- Check results are stored and visible on a dashboard.
- Alerts reach the owner with failing samples.
- At least one reconciliation against a source of truth runs on every load.

## Pitfalls
- Hundreds of noisy checks that everyone ignores; start with few, high-value checks.
- Testing only the final tables, so errors are found far from their cause.
- Static volume thresholds that fire every weekend or holiday; compare with seasonal history.
- Checks that pass on empty tables (no nulls because no rows); pair with volume checks.
- No owner for failures, so alerts go unanswered.
