---
name: dashboard-builder
description: Builds a decision-focused metrics dashboard with defined metrics, correct queries, clear charts and freshness indicators for a named audience.
category: data
triggers: [dashboard, kpi dashboard, metrics dashboard, bi report, metabase, grafana, looker studio, analytics dashboard]
agents: [design-master, backend-data-master, qa-perf-a11y-master]
---
# Build a decision-focused dashboard

A dashboard that answers a specific audience's recurring questions with trusted numbers, at a glance, without misleading charts.

## When to use
- A team asks for "a dashboard" for a product, sales or operations area.
- Existing dashboards disagree with each other or nobody uses them.
- Moving ad hoc spreadsheet reporting to a BI tool.
- Building an in-app analytics page for customers.

## Steps
1. Write the brief: audience, the 3 to 5 decisions they make with it, refresh cadence, and the time zone and currency for reporting.
2. Define each metric in a metrics table before charting: name, formula in words, SQL source, grain, filters, owner. Example: "Active customers: distinct customers with at least one paid order in the trailing 28 days, excluding test accounts".
3. Build queries against modeled tables (facts and dimensions), not raw app tables. Put shared metric logic in a view or semantic layer so every chart uses one definition.
4. Layout top to bottom: headline KPIs with comparison (vs previous period and target), then trends over time, then breakdowns, then detail tables. Most important number top left.
5. Chart choice: line for trends over time, bar for comparing categories, stacked only when the parts sum to a meaningful whole, tables for exact lookups. Avoid pie charts with more than 3 to 4 slices and avoid dual axes.
6. Honest axes: bar charts start at zero; label units and periods; show incomplete current periods as partial or exclude them.
7. Accessibility: do not rely on color alone (add labels or patterns), keep text contrast at least 4.5:1, and use a colorblind-safe palette.
8. Show data freshness ("data as of 06:00 UTC") and a link to the metric definitions on the dashboard.
9. Performance: pre-aggregate heavy queries into daily tables, cache results for the refresh interval, and keep each panel query under a few seconds.
10. Access control: row-level filters for tenant or region data; never embed database credentials in client code; use the BI tool's signed embedding for customer-facing views.
11. Validate numbers against a source of truth (finance report, billing system) for at least one past period before launch.

## Checks (done when)
- Every chart maps to a decision in the brief.
- Metric definitions are written down and match the SQL.
- Headline numbers reconcile with a trusted source for a past period within an agreed tolerance.
- Freshness timestamp and time zone are visible.
- Dashboard loads within the agreed time on production data.

## Pitfalls
- Vanity metrics (cumulative totals that only grow) hide trends; prefer rates and period values.
- Averages over skewed data (revenue per user) mislead; add median or distribution.
- Mixing time zones between sources shifts daily totals.
- Too many panels; if a chart has no decision behind it, remove it.
- Silent filter defaults (only last 7 days, excluding a region) that viewers do not notice; show active filters.
