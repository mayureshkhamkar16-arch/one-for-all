---
name: agent-self-evaluation
description: Adds a verification step where the agent checks its own output against explicit criteria and evidence before finishing; use to cut false done claims.
category: agents
triggers: [self check, self evaluation, verify before done, agent verification, self critique, false success, check own work]
agents: [red-team-self, qa-jury]
---
# Make an Agent Verify Its Own Work

Before declaring done, the agent runs concrete checks, compares results to stated criteria, and reports pass or fail with evidence instead of confidence.

## When to use
- The agent often says a task is complete when it is not.
- Outputs need to meet a checklist (tests pass, file exists, format valid).
- You cannot afford a human review on every run but need a quality floor.
- You want a cheap filter before a more expensive reviewer or human.

## Steps
1. Write acceptance criteria at task start, as checkable statements: "tests in `tests/` pass", "output is valid JSON matching schema X", "no file outside `src/` changed". Store them with the run.
2. Prefer executable checks over model judgment. Map each criterion to a command or assertion: run the test suite, a linter, a schema validator, `git diff --stat`, an HTTP request.
3. Add a verify phase after the work phase. The agent runs every check and records command, exit code and the relevant output lines.
4. For criteria that need judgment (tone, completeness), use a separate review prompt with a fresh context that sees only the criteria and the output, not the work history. Ask for a verdict per criterion with a quoted line as evidence.
5. Gate completion: if any check fails, the agent gets one to three repair attempts with the failure output, then stops and reports what failed. No silent retries beyond the cap.
6. Final report format: each criterion, pass or fail, evidence, and anything not checked with the reason.
   ```
   [PASS] unit tests: `npm test` exit 0, 142 passed
   [FAIL] schema: output.json missing required field "id" (line 3)
   [SKIP] load test: no staging environment available
   ```
7. Periodically sample passed runs for human review to measure the verifier's false-pass rate. If above your threshold (for example 5 percent), add or tighten checks.

## Checks (done when)
- Every task run stores explicit acceptance criteria.
- At least one executable check exists for each criterion that can be automated.
- The final report lists evidence per criterion, not a general claim.
- Repair attempts are capped and the cap is enforced in code.
- A measured false-pass rate exists from human-sampled runs.

## Pitfalls
- Asking the same context "are you sure?": it tends to agree with itself. Use fresh context or real commands.
- Vague criteria like "works well": nothing can fail them. Make them observable.
- Letting the agent edit tests to make them pass: forbid changes to check files during repair, or diff them.
- Unlimited repair loops: they burn budget on impossible tasks. Cap and escalate.
- Reporting only failures: also list what was not checked so reviewers see the gaps.
