---
name: cost-tracking
description: Tracks operating costs across cloud, SaaS, AI usage and vendors with tagging, monthly budgets, anomaly alerts and cost per unit of business value.
category: operations
triggers: [track costs, saas spend, cloud bill, budget alert, cost per customer, spend report, unit economics, vendor costs]
agents: [cloud-finops-master, observability-watchdog]
---
# Cost Tracking

All recurring spend is in one ledger with an owner, budgets alert before overruns, and leaders see cost per unit (per customer, order or request) every month.

## When to use
- Spend is spread across many cards, invoices and cloud accounts.
- A bill spiked and nobody knew until month end.
- Planning budgets for next quarter.
- Pricing decisions need cost per customer or per request.

## Steps
1. Build a spend inventory: vendor, product, owner team, billing method, amount, currency, cycle, renewal date, notice period, contract link.
2. Pull sources monthly: card and bank exports, accounts payable, cloud billing exports, SaaS admin consoles, AI provider usage dashboards.
3. Tag cloud resources with at least `team`, `service`, `env`; report untagged spend as its own line and drive it toward zero.
4. Set monthly budgets per team and per major vendor. Alert at 50, 80 and 100 percent of forecast, sent to the owner team channel.
5. Add anomaly detection on daily cloud and AI usage: flag a day more than a set multiple of the trailing 14-day median.
6. Compute unit costs:

```text
cost_per_active_customer = (infra + third_party_per_usage) / monthly_active_customers
ai_cost_per_task = model_spend / successful_tasks
```

7. Review renewals 60 days ahead: usage, seats assigned vs used, alternatives. Cancel or downsize before the notice deadline.
8. Reclaim idle seats monthly (no login in 60 days) and idle cloud resources (unattached volumes, stopped instances with storage).
9. Publish a one-page monthly report: total vs budget, top 5 changes with reasons, unit costs trend, actions taken.

## Checks (done when)
- Every vendor in the inventory has an owner and renewal date.
- Untagged cloud spend is reported and below the agreed share.
- Budget alerts reach the owner channel (tested once).
- Unit cost metrics are computed for the last 3 months.
- Upcoming renewals within 60 days each have a decision recorded.

## Pitfalls
- Tracking invoices only and missing usage-based charges that land on cards.
- Mixing currencies without a stated conversion rate and date.
- Budgets with no owner; alerts nobody acts on.
- Missing auto-renew notice periods; put the notice date, not the renewal date, on the calendar.
- Cutting costs that protect reliability or security without a risk review.
