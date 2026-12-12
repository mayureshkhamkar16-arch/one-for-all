---
name: incident-response
description: Runs production incidents with clear roles, severity levels, mitigation first and blameless postmortems; use when something is down or after an outage.
category: devops
triggers: [incident, outage, production down, sev1, incident commander, postmortem, status page, mitigation, rollback now]
agents: [runbook-generator, debug-loop, observability-watchdog]
---
# Incident Response

Incidents are declared early, mitigated fast, communicated clearly, and turned into fixes through a blameless review.

## When to use
- Users are affected or a key alert fires and the cause is unclear.
- Security or data-integrity issue suspected (also follow the security incident process).
- After any significant incident, to run the review.

## Steps
1. Declare early: open an incident channel or bridge, name it with date and short symptom, and set severity:
   - SEV1: critical journey down or data loss for many users.
   - SEV2: major degradation or a key feature down for some users.
   - SEV3: minor impact, workaround exists.
2. Assign roles: Incident Commander (coordinates, decides, does not debug), Operations lead (hands on keyboard), Communications lead (status page, stakeholders), Scribe (timeline).
3. Mitigate before root-causing: roll back the last deploy, disable the feature flag, fail over, scale up, block abusive traffic, or shed load. Ask "what changed?" first (deploys, config, traffic, dependencies).
4. Keep a timestamped timeline in the channel: observations, actions, who did them, and results.
5. Communicate on a cadence: internal updates every 15 to 30 minutes for SEV1; public status page updates with impact, scope and next update time; no speculation on cause.
6. Escalate when stuck for 15 to 30 minutes without progress: page the owning team, the vendor, or leadership as the policy says.
7. For suspected security incidents, preserve evidence (logs, snapshots) before cleanup and bring in the security team and, where required, legal counsel for notification duties.
8. Resolve when impact has ended and is verified by metrics; keep monitoring for recurrence.
9. Postmortem within 5 business days for SEV1 and SEV2: summary, impact (users, duration, money if known), timeline, contributing factors, what went well, what was lucky, and action items with owners and due dates.
10. Keep it blameless: focus on systems and decisions given the information available then; ask "how did the system allow this?"
11. Track action items to completion and review trends across incidents quarterly.

## Checks (done when)
- Incident has a severity, an IC, and a timeline from detection to resolution.
- Time to detect, time to mitigate and time to resolve are recorded.
- Status page was updated at start, during and at resolution for customer-facing incidents.
- The postmortem is published and every action item has an owner and date.
- Repeat incidents from the same cause are linked to the earlier postmortem.

## Pitfalls
- The IC also debugging; coordination stops and nobody tracks the whole picture.
- Hunting root cause while users suffer, when a rollback would restore service now.
- Too many people making changes at once; one operator executes, others suggest.
- Blame in postmortems leads people to hide information next time.
- Action items without owners or dates never get done.
