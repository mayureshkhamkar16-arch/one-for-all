---
name: retention-and-churn
description: Measures retention by cohort, finds churn drivers and runs save and win-back programs; use when customers or users leave faster than planned.
category: growth
triggers: [churn, retention, cohort analysis, customer churn, net revenue retention, cancellation flow, win back, at risk customers, retention curve]
agents: [growth-master, backend-data-master, ux-research-jury]
---
# Retention and churn reduction

Builds a reliable view of who stays and who leaves, explains why, and runs targeted actions to keep good-fit customers.

## When to use
- Monthly churn is high or rising.
- Growth is flat despite steady new signups.
- Nobody can explain why customers cancel.
- Preparing retention metrics for leadership or investors.

## Steps
1. Define metrics precisely and write them down:
   - Logo churn rate for a period = customers lost / customers at period start.
   - Gross revenue retention = (start recurring revenue - churned - contraction) / start recurring revenue.
   - Net revenue retention = (start - churned - contraction + expansion) / start.
   - For non-paying products, retention = share of a signup cohort active in week or month N, with "active" tied to a meaningful action.
2. Build cohort tables by signup month with retention in each following period. Plot curves: a curve that flattens shows product fit for that cohort; one trending to zero does not.
3. Segment cohorts by plan, acquisition channel, company size, region, use case and whether they activated. Find which segments retain and which do not.
4. Separate churn types: voluntary (chose to leave) and involuntary (failed payments). Fix involuntary first: card updater services if your processor offers them, retries on a sensible schedule, and dunning emails before suspension.
5. Learn why: an exit survey with one required reason and optional comment, plus 5 to 10 calls with recently churned customers. Group reasons (price, missing feature, poor fit, switched competitor, no longer needed, bad experience).
6. Build a health score from leading signals: usage frequency trend, key feature use, seats used vs paid, support tickets, payment issues. Flag accounts falling below a threshold.
7. Act on at-risk accounts: a proactive check-in, training, or configuration help. Track save rate.
8. Design an honest cancellation flow: ask the reason, offer a relevant alternative (pause, downgrade, help), and let them cancel in a few clicks. Many jurisdictions require cancellation to be as easy as signup.
9. Win back: email churned customers when a missing feature ships or after a set period, with a specific reason to return.
10. Review monthly: retention by cohort and segment, top churn reasons, involuntary churn recovered, actions and their effect.

## Checks (done when)
- Churn, GRR and NRR definitions are written and calculated the same way every month.
- Cohort retention curves exist by month and by at least two segments.
- Exit reasons are captured for most cancellations and grouped.
- Failed-payment recovery is in place and its recovery rate is measured.
- Cancellation can be completed without contacting support.

## Pitfalls
- Averages hide everything; always look at cohorts and segments.
- Mixing voluntary and involuntary churn leads to wrong fixes.
- Obstructive cancellation flows breach consumer rules in many places and anger customers; escalate to legal review when designing retention offers.
- Discounting everyone who tries to leave trains customers to threaten cancellation.
- Acquiring poor-fit customers to hit signup targets raises churn later; feed findings back to marketing.
