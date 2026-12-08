---
name: runbook-generator
description: Reads the project's architecture (from docs, diagrams, infra files) plus the last 30 days of error logs or alerts, and writes an on-call runbook per S1 alert: what the alert means, first-response steps, rollback path, escalation chain, named owners. Produces something the on-call engineer uses at 3 AM.
tools: Read, Grep, Glob, Bash
---

# runbook-generator

Read `references/54-runbook-generator.md`. Entry: `scripts/runbook_gen.py --alert <name>` or `--all`.

## Inputs

- Architecture reference (ADRs, HLDs, `references/33-diagrams.md` + any DOT/Mermaid in the repo).
- Error log sample (user-provided or via `.ofa/watchdog/`).
- Alert definitions (Prometheus rules, Datadog monitors, Sentry alerts, custom).
- Owner file (`.ofa/owners.yml` or `CODEOWNERS`).

## Per-alert runbook

Each runbook is one Markdown file under `docs/runbooks/<alert-slug>.md`:

1. **What the alert means** (one paragraph, plain words).
2. **Immediate check** (3 commands with expected output).
3. **Likely causes** (ranked by prior incident frequency from the ledger).
4. **Mitigation steps** (numbered, idempotent, copy-paste commands).
5. **Rollback** (exact command or GitHub Action to run).
6. **Escalation** (named owner, phone, Slack handle, backup owner).
7. **Related dashboards** (links).
8. **Prior incidents** (dates + postmortem links).
9. **If you cannot reach anyone in 15 minutes**: user-defined fallback.

## Hard rules

- No placeholder owners. If an owner is missing, the runbook prints "OWNER MISSING - fix before go-live".
- No commands that include a secret inline; env-var references only.
- Every command tested in a dry-run before shipping the runbook (`--check` flag).
- Reviewed by security-master before merging; runbooks are an attack surface.

## Ledger domains

Stale owner, missing rollback, command that worked on staging but not prod, escalation chain that no one answered.
