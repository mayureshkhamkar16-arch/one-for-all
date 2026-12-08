# 29 - Seven-question gate

Pattern comes from the `elementalsouls/Claude-BugHunter` triage approach. Before any finding is written up, before any fix is proposed, run the seven questions. A finding that fails the gate is noise and never leaves the session.

Apply to:

- Security review in HARDEN mode.
- AUDIT mode findings before the report.
- PR review (security or legal tagged files).
- Any "this looks like a bug" moment before opening an issue.
- Incident forensics before escalating.

## The seven questions

1. **Is it in scope?** Does the finding sit inside the system the user owns or the one they are authorized to test? If no, stop and tell the user.
2. **Is the impact real?** Describe the worst case in one sentence with a concrete attacker, a concrete action, and a concrete consequence. "User could do X, which lets them Y, which causes Z." If the chain breaks, drop the finding.
3. **Is it reachable?** Can an untrusted user get to this code path? Walk the request from the edge inward. Authentication, authorization, feature flag, geofence, rate limit, env toggle; any of them may block it.
4. **Does it already have a control?** CSP, parameterized query, framework default escape, same-origin policy, WAF rule. If an existing control makes the bug impossible in production, downgrade severity or drop.
5. **Does the evidence redact cleanly?** Screenshots with cookies, session tokens, PII, or internal URLs are not evidence until redacted. If evidence cannot be redacted without losing the proof, say so and ask the user how to share.
6. **Is the fix smaller than the bug?** The smallest fix that fully closes the issue, with a test. If the fix is a rewrite, open an ADR, not a hot patch.
7. **Is the report already written?** Reuse the ledger entry if one matches. Do not re-write findings that the team already knows.

Scoring rule: a finding passes only if questions 1, 2, 3, and 5 are solid yes. 4, 6, and 7 may be "no" but the report must say so.

## Severity after the gate

- **S1 critical.** Unauthenticated remote code execution, auth bypass to admin, mass data exfiltration, payment integrity.
- **S2 high.** Authenticated privilege escalation, SSRF to internal services, significant PII leakage, destructive action without confirmation.
- **S3 medium.** Rate limit missing on sensitive endpoint, missing headers, outdated dependency with no exploit path, missing audit log.
- **S4 low.** Cosmetic, verbose errors, missing nice-to-have header, best-practice gap.

Everything S1 and S2 blocks release gate G5. S3 opens a ticket with an owner. S4 is a nit, grouped in a cleanup PR.

## Output shape

```md
# Finding <id> - <title>

## Gate
- In scope: yes / no (where)
- Impact: <one sentence>
- Reachable: yes / no (why)
- Existing control: yes / no (which)
- Evidence redacted: yes / no
- Fix is smallest: yes / no (summary)
- Already reported: yes / no (ledger ref)

## Severity
<S1 / S2 / S3 / S4>

## Reproduction
<step by step, with redacted evidence>

## Fix
<diff or spec>

## Test
<one line test that fails before and passes after>
```

## Model routing

- Gate questions 1 through 7: XL on security-tagged files, L elsewhere.
- Writing the reproduction: M.
- Writing the fix: L.
- Writing the test: L.
