# 49: Observability watchdog

Entry: `python3 scripts/watchdog.py`. Agent: `agents/observability-watchdog.md`. Reads `.ofa/watchdog.yml` (config) and `.ofa/watchdog/signals.json` (current signal values).

## Why

After ship, teams drown in dashboards. The watchdog watches four signals that actually matter and nudges when they drift. Nudges only, never auto-fixes, never pages a human; wire paging into your own stack.

## Signals watched

### 1. Error rate

- Measure: errors per minute over the last 15 minutes, as a rolling average.
- Baseline: median over the last 7 days at the same hour of day (day-of-week aware).
- Threshold: current over baseline greater than 3.0, OR absolute over 10 errors per minute on a surface that normally sees zero.
- Nudge: "Error rate at <N>/min, baseline <B>/min for this hour on <weekday>. Top endpoints: <list>. Suggested next action: open <runbook>."

### 2. Latency p95 over SLO

- Measure: p95 of request latency over the last 15 minutes.
- Baseline: the SLO declared in `.ofa/watchdog.yml` per route; a missing SLO defaults to "no alert".
- Threshold: current p95 over SLO by 1.5x for 10 minutes, OR by 2x for 2 minutes.
- Nudge: "p95 at <N>ms vs SLO <S>ms on <route>. Downstream: <dependency timings if available>."

### 3. Cost burn vs budget

- Measure: spend-to-date for the current billing cycle, as a fraction of the declared monthly budget.
- Threshold: spend fraction exceeds the time fraction by 15 percent (e.g. 75 percent spent on day 15 of a 30-day month).
- Nudge: "On day <D>/30 spend is <S>% of budget. Top drivers: <top-3 services by cost delta>."

### 4. Complaint volume

- Measure: count of items in the configured channels (support inbox, Twitter mentions, Slack channel) carrying matched keywords.
- Keywords: configurable per project; defaults include "broken", "not working", "down", "error", "slow", "crash", "lost", "refund".
- Threshold: count over 2x the trailing 7-day median for the same hour, OR the first occurrence of a severity-1 keyword ("down", "breach", "leaked", "charged twice").
- Nudge: "Complaint spike on <channel>: <N> hits (median <M>). Top keyword: <k>. Sample: <first-N-lines>."

## Config shape

```yaml
# .ofa/watchdog.yml
error_rate:
  source: prometheus://...
  per_endpoint: true
latency:
  slo:
    /api/checkout: 300
    /api/search: 500
    default: 1000
cost:
  monthly_budget_usd: 1200
  source: aws-cur://...
complaints:
  channels:
    - slack://support
    - email://help@example.com
  keywords_extra:
    - "payment failed"
    - "cannot login"
```

## Signal file

The orchestrator writes current signal values into `.ofa/watchdog/signals.json` as JSON. The watchdog reads it; it does not fetch from Prometheus or AWS itself. Wire the ingest from your own pipeline (cron job, webhook handler, GitHub Action)  -  the watchdog stays stdlib-only and local.

## Output

One Markdown summary per run at `.ofa/watchdog/<date>.md`:

```
# Watchdog  -  2026-12-08T10:00Z

## Error rate  -  NUDGE
Current 4.2/min, baseline 1.1/min for Mondays 10am.
Top endpoints: /api/checkout (3.1/min), /api/login (0.8/min).
Suggested: open runbooks/checkout-errors.md.

## Latency p95  -  ok
All routes within SLO.

## Cost  -  ok
Day 8/30, spend 24% of budget (expected 27%).

## Complaints  -  NUDGE
Slack #support spike: 12 hits in last hour (median 3).
Top keyword: "payment failed". Sample: "..."
```

## Rules

- **Never silently escalate.** A nudge is a nudge; paging is the user's integration.
- **Dedup by cooldown.** Each signal has a per-signal cooldown in `.ofa/watchdog.yml` (default 30 minutes) so a sustained incident is one nudge per cooldown window, not a stream.
- **Baselines are day-of-week aware.** A Monday 9am baseline is not the same as a Sunday 9am baseline.
- **No false precision.** Below 100 samples a baseline is labelled "preliminary".

## Failure modes

- Signals file missing or stale (over 30 minutes old): the watchdog exits with code 1 and writes a note; the orchestrator surfaces it at next intake.
- Config missing: exits with code 2 and prints the minimal config to create.
- A single signal source down: the other three are still reported.
