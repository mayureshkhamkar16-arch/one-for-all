---
name: cohort-and-funnel-analysis
description: Builds cohort retention tables and conversion funnels from event data with clear definitions, time windows and segment comparisons.
category: data
triggers: [cohort analysis, retention, funnel, conversion funnel, churn, activation, retention curve, drop off]
agents: [growth-master, backend-data-master]
---
# Cohort retention and conversion funnels

Retention and funnel numbers that use explicit definitions and windows, so teams can compare segments and releases without arguing about the math.

## When to use
- Measuring whether new users stick around after signup or first purchase.
- Finding which onboarding or checkout step loses the most people.
- Comparing retention before and after a product change.
- Building a growth dashboard from raw event data.

## Steps
1. Define the cohort event (signup, first paid order) and the return event (any active session, a purchase, a core action). Write the definitions next to the query.
2. Choose the period (day, week, month) and whether retention is "returned in period N" (classic) or "returned in period N or later" (unbounded). State which.
3. Cohort retention query shape:
   ```sql
   with cohort as (
     select user_id, date_trunc('week', min(ts)) as cohort_week
     from events where name = 'signup' group by user_id
   ), activity as (
     select distinct user_id, date_trunc('week', ts) as week
     from events where name = 'core_action'
   )
   select c.cohort_week,
          extract(day from a.week - c.cohort_week) / 7 as week_n,  -- Postgres syntax
          count(distinct a.user_id) as retained
   from cohort c join activity a on a.user_id = c.user_id and a.week >= c.cohort_week
   group by 1, 2;
   ```
   Divide by cohort size for rates. Only report periods that are complete for that cohort.
4. Funnel: define ordered steps and a conversion window (for example all steps within 7 days of step 1). Count users who reached each step in order, with each step timestamp after the previous one.
5. Report both step-to-step conversion and conversion from the top. Find the largest absolute drop, not only the lowest percentage.
6. Segment by acquisition channel, platform, country or plan to find where retention differs. Keep segments large enough to be stable (for example at least a few hundred users per cell).
7. Exclude internal and test users, bots and duplicate accounts with a shared filter.
8. Visualize retention as a triangle heatmap and as curves per cohort; a curve that flattens shows a retained core.
9. When comparing before and after a change, compare cohorts with equal age and account for seasonality; use an experiment when you need causal claims.

## Checks (done when)
- Cohort and return event definitions are written next to the query.
- Incomplete periods are excluded or marked.
- Cohort sizes sum to the total new users for the range.
- Funnel steps enforce order and the conversion window.
- Segments with small samples are flagged.

## Pitfalls
- Counting users in a step without requiring earlier steps inflates later conversion.
- Including the current partial week makes the latest cohort look like it is churning.
- Mixing calendar and relative periods confuses readers; label the axis as period since cohort start.
- Event tracking changes mid-period create false drops; annotate tracking releases.
- Reading correlation in segments as causation; a channel with better retention may attract different users.
