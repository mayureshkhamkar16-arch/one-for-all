---
name: alerting-and-oncall
description: Designs symptom-based alerts, SLO burn-rate paging and a humane on-call rotation; use when alerts are noisy, missed, or nobody knows who responds.
category: devops
triggers: [alerting, on call, pager, alert fatigue, burn rate alert, slo alert, escalation policy, alertmanager, runbook link]
agents: [observability-watchdog, runbook-generator, devops-master]
---
# Alerting and On-Call

Pages fire only for user-impacting problems that need a human now, each with a runbook, and the rotation is sustainable.

## When to use
- On-call gets many pages per shift and most are ignored.
- Customers report outages before alerts do.
- Setting up the first on-call rotation for a team.

## Steps
1. Split alerts into two classes: page (urgent, user impact, needs action now) and ticket (needs action within days). Everything else is a dashboard, not an alert.
2. Page on symptoms, not causes: error rate, latency SLO, availability of key journeys, queue age. Leave CPU, memory and disk for tickets unless they predict imminent failure (disk full within hours).
3. Use multi-window, multi-burn-rate SLO alerts. For a 99.9% 30-day SLO, a common set is: page when both the 1 hour and 5 minute burn rates exceed 14.4, or both the 6 hour and 30 minute rates exceed 6; ticket when both the 3 day and 6 hour rates exceed 1.
4. Every alert has: a clear title with service and symptom, severity, a dashboard link, a runbook link, and the owning team label.
```yaml
- alert: CheckoutHighErrorBudgetBurn
  expr: slo:checkout_errors:burnrate1h > 14.4 and slo:checkout_errors:burnrate5m > 14.4
  labels: { severity: page, team: payments }
  annotations:
    summary: "Checkout burning error budget fast"
    runbook_url: "https://runbooks.example.internal/checkout-burn"
```
5. Route with Alertmanager or the paging tool: group related alerts, inhibit child alerts when a parent fires, and set escalation (primary, then secondary after 5 to 15 minutes, then manager).
6. Rotation: at least 4 to 6 people for weekly primary; follow-the-sun across time zones if possible; hand-off notes at each change; compensate or give time off after heavy shifts, following local labor rules.
7. Test paths monthly: a synthetic test page must reach the on-call phone.
8. Review weekly: count pages per shift, mark each actionable or not, delete or demote alerts that were not actionable twice.
9. Add synthetic checks from outside your network for public endpoints, so a full outage of your monitoring network still alerts.
10. Monitor the monitoring: a dead-man's-switch alert that fires if the alert pipeline stops sending its heartbeat.

## Checks (done when)
- Each paging alert has a runbook link that opens and is current.
- Pages per on-call shift are tracked and trending down toward a target (for example under 2 per day).
- A synthetic outage triggers a page within the target time.
- Escalation reaches a second person if the first does not acknowledge.
- The heartbeat alert fires when the alert pipeline is stopped in a test.

## Pitfalls
- Paging on every warning trains people to ignore pages.
- Static thresholds on latency without traffic minimums page at 3am on 2 requests; require a minimum rate.
- Alert routing tied to individuals instead of schedules breaks on vacations.
- Runbooks that say only "investigate"; include first checks, commands and safe mitigations.
- No severity separation between business hours and night; route low-urgency to tickets.
