# 54: Runbook generator

Entry: `python3 scripts/runbook_gen.py --alert <alert-name>`. Agent: `agents/runbook-generator.md`. Reads `.ofa/alerts.yml` and `.ofa/owners.yml`; writes `runbooks/<alert-slug>.md`.

## Why

An on-call engineer woken at 3am needs a copy-paste checklist, not a novel. Every S1 alert in the project gets a runbook with concrete steps, named owners, and a rollback path tested on staging.

## Input: alerts file

```yaml
# .ofa/alerts.yml
alerts:
  - name: checkout-error-spike
    severity: S1
    signal: error rate on /api/checkout > 5x baseline for 2 minutes
    likely_causes:
      - payment gateway timeout
      - database row lock on orders table
      - new deploy with regression
    related_services:
      - payment-gateway
      - orders-service
      - cdn
  - name: database-cpu-pegged
    severity: S1
    signal: db CPU > 85% for 5 minutes
    ...
```

## Input: owners file

```yaml
# .ofa/owners.yml
services:
  payment-gateway:
    primary: "Asha K <asha@example.com>"
    backup: "Vikram M <vikram@example.com>"
    escalation: "CTO <cto@example.com>"
    on_call_rotation: pagerduty://schedule/P123
  orders-service:
    primary: "Rohan D"
    backup: "Priya S"
```

## Output: runbook shape

Nine sections, every one mandatory, with a copy-paste command per step:

### 1. Detect

How to see the signal firsthand. The exact dashboard URL, the exact Prometheus query, the exact log filter.

### 2. Triage

Three fast checks to classify severity before paging:

- Is the user-facing surface down for real? `curl -I https://<prod-host>/api/<endpoint>`
- Is the alert firing on one host or all? `kubectl get pods -l app=<service>` or equivalent.
- Is this a known deploy? `git log --since=1.hour main` to see recent merges.

### 3. Contain

Stop the bleed before fixing. Specific to the alert:

- For a deploy-caused regression: `kubectl rollout undo deployment/<service>` or equivalent.
- For a database overload: raise rate limit at the gateway, not at the app.
- For a third-party outage: flip the feature flag that routes around it.

### 4. Rotate

Secrets or credentials to rotate if containment points at them. Default empty; filled in by the agent when the likely cause involves auth, keys, or sessions.

### 5. Verify

How to confirm the signal has cleared. Not just "wait for the alert to go green"; a positive synthetic check:

- `curl -sS https://<prod-host>/api/<endpoint>/healthz` returns 200 and the expected JSON.
- A one-off integration test runs green: `pnpm test:smoke`.

### 6. Escalate

Who to page if the above does not resolve in 15 minutes. Pulled from `owners.yml`.

### 7. Rollback

Full rollback steps, tested on staging:

- Git revert the suspect commit range.
- Redeploy the previous image tag.
- Run data-migration rollback if applicable; `migration-safety` agent is called inline when the rollback touches a migration.

### 8. Communicate

Templates for the user-facing statement:

- Status page update (short, factual).
- Internal incident channel (full).
- Customer-facing email when it crosses the duration threshold.

### 9. Postmortem

Outline for the blameless postmortem, written within 48 hours of resolution:

- Timeline with timestamps.
- Impact in users and dollars.
- Root cause.
- What went well, what went wrong, what we are changing.
- Action items with owners and due dates.

## Hard rules

- **No step without a command.** A step that reads "investigate the database" without a specific query is useless at 3am. The agent refuses to write a step without a verb and an artefact.
- **Owners are named, not roles.** "The on-call engineer" is useless; pull the current name from the rotation at `owners.yml`.
- **Dry-run checked.** Every command that could fire in production carries a `confirm:` marker:
  ```
  # confirm: this will restart every pod of orders-service in production
  kubectl rollout restart deployment/orders-service
  ```
- **Rollback path tested.** The agent refuses to write a rollback step without the artefact that proves it was tested (link to the staging run, or the test receipt).
- **No vendor product names in headings.** "PagerDuty escalation" is fine in a body; the section header stays "Escalate".

## Flags

- `--alert <name>`: required.
- `--staging-url <url>`: if present, test commands run against staging first; the output notes "tested on staging <date>".
- `--dry-run`: writes the draft to stdout; does not create the file.
- `--out <path>`: override the default path (default `runbooks/<alert-slug>.md`).

## Honesty rules

- Causes are "likely" unless confirmed in a prior postmortem; the agent does not invent root causes.
- "Tested on staging" without a receipt is removed from the output.
- Escalation chain cuts off at the real escalation ceiling for the org; the agent refuses to escalate past the owner graph.

## Failure modes

- `alerts.yml` missing: exits with code 2 and prints the minimum content to create.
- `owners.yml` missing: exits with code 2; the agent will not invent on-call names.
- Alert name not in file: exits with code 2 and lists the known alert names.
