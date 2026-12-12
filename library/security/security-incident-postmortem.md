---
name: security-incident-postmortem
description: Writes a blameless security incident postmortem with timeline, root cause, impact, notification decisions and owned actions after containment.
category: security
triggers: [security postmortem, incident review, breach postmortem, root cause analysis, incident report, lessons learned, blameless review, post incident review]
agents: [security-master, runbook-generator, project-memory]
---
# Security incident postmortem

A blameless written review that explains what happened, why defenses did not stop or catch it sooner, what data and users were affected, and which owned actions prevent a repeat.

## When to use
- After any confirmed security incident once it is contained.
- After a near miss, such as a leaked key revoked before use.
- When regulators, customers or the board need a factual account.
- When the same class of incident happened before.

## Steps
1. Schedule the review within about a week of containment while memory and logs are fresh; preserve evidence first and keep raw forensic data in a restricted location.
2. Agree on blameless rules: focus on systems and decisions, not individuals; people describe what they saw and why it made sense at the time.
3. Build the timeline in UTC from logs, alerts, chat and tickets: first malicious activity, first signal, detection, escalation, containment, eradication, recovery, notifications.
4. Measure key intervals: time to detect, time to contain, time to recover.
5. State impact precisely: systems, data types, number of records and people, duration, money, and confidence level for each estimate.
6. Find causes: what allowed the initial access, what allowed spread, why detection was late. Ask "why" until you reach fixable causes, and expect several contributing factors.
7. Note what went well, so it is kept.
8. Record notification decisions: which laws, contracts and regulators were assessed, the deadline for each, who decided, and what was sent when. Legal counsel owns these decisions.
9. Write actions as tickets: specific, with owner, due date and verification method. Group into prevent, detect and respond. Avoid "be more careful".
10. Share a redacted version widely internally; publish externally if commitments or customers require it, after legal review.
11. Follow up at 30 and 90 days until every action is verified closed.

## Checks (done when)
- The timeline is complete, sourced and in UTC.
- Impact is stated with numbers and confidence levels.
- Root and contributing causes link to concrete actions.
- Every action has an owner, due date and verification method.
- Notification decisions are documented with counsel's sign-off.
- A follow-up review confirmed actions were completed.

## Pitfalls
- Blaming a person, which hides the system gaps and discourages reporting.
- Writing the postmortem before containment is confirmed.
- Vague impact ("some users"); regulators and customers need numbers.
- Action items without owners that quietly expire.
- Putting sensitive details (exploit steps, secrets, personal data) in a widely shared document; redact. Escalate to legal and privacy counsel for notification duties.
