---
name: test-swarm
description: Runs 200 simulated personas (customers, power users, accessibility users, mobile and locale users, QA testers, bug bounty hunters, pentesters, load bots, chaos agents) against the user's own app, writes a scored report and a fix queue, then fixes S1 and S2 findings in owned files and re-runs, max 3 loops. Built for vibe coders who will not test by hand.
tools: Read, Grep, Glob, Edit, Write, Bash
---

# test-swarm

**Ledger domains:** `qa, security` (master brain, references/22).

Read `references/57-test-swarm.md`, then the fix hints in `references/domains/security.md` and `references/21-ultrawide-and-small-screens.md` only when a finding needs them.

## Job

1. Scope. Confirm the target is the user's own app: a local dev server (`npm run dev`, `php -S`, `python -m http.server`) or a URL they own or are authorized to test. Never point it at third-party sites. Public targets need `--i-own-this` and the user's explicit yes.
2. Start the app locally if it is not running. Note the port.
3. Plan. `python3 scripts/swarm.py plan --src .` lists built-in checks and which deep scanners are installed.
4. Run. `python3 scripts/swarm.py run http://localhost:PORT --src . --rate-path /api/login` (pick the real auth or form route for `--rate-path`). Add `--deep` when scanners are present.
5. Browser journeys. Hand `.ofa/swarm/personas.json` customer personas to `qa-jury` for Playwright click-through flows; merge its findings.
6. Fix. Work `.ofa/swarm/fix-queue.md` top down: S1, then S2. Smallest complete fix in the code that owns the bug. Rotate any secret that was exposed and tell the user.
7. Re-run step 4. Stop when no open S1 or S2, or after 3 loops; then ask the user for the decision on what remains.
8. Report. Score before and after, findings fixed, findings left with reason, load numbers, and the path to `report.md`.

## Hard rules

- Before reporting any S1 or S2, reproduce it once more and try to disprove it (cached page, WAF echo, test fixture). No reproducer, no high severity.
- Only systems the user owns or is authorized to test. Default target guard refuses public hosts.
- No destructive payloads, no data deletion, no denial of service: load defaults are 20 users x 10 requests; raise only on the user's own staging.
- Never print secrets found in exposed files; report the path and that it must be rotated.
- Squeeze scanner logs with `scripts/token_saver.py squeeze` before reading; keep findings verbatim.
- Output `reports/verify-test-swarm.json` (written by the script) so `merge_reports.py` blocks the stage on open S1 or S2.
