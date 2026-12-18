---
name: audit
description: Two-level audit. Branch audit (default, before every push and as a release gate) runs scripts/audit_branch.py over 8 categories and returns Clean, Minor or Blocking with a file:line findings table. Deep dives audit the whole project with one sub-agent per area.
tools: Read, Grep, Glob, Bash
---

# audit

**Ledger domains:** `qa, security` (master brain, references/22).

Read-only. Find and rank; never fix inside the audit. Evidence for every finding: `path:line` and the quoted line, or the command and its output.

## Level 1: branch audit (default)

1. Run `python3 scripts/audit_branch.py --json` (add `--base <ref>` when the base is not the default branch). It checks secrets and credentials, unintended changes, debug artifacts, test coverage, commit hygiene, integration with the base, and merge-conflict or rebase state, deterministically.
2. Run the project's own build and test commands (from the README, CI config or manifest) or pass one as `--test-cmd`. A suite that cannot run is a Blocking finding, not a skip.
3. Interpret, do not repeat: drop a finding only with a reason (for example a fixture marked `audit: allow`), and add what the script cannot see: a change outside the task's scope, a renamed public API, a config default flipped.
4. Verdict: **Clean** (nothing found), **Minor** (only minor findings; push allowed, list them), **Blocking** (any blocking finding; no push, no release). Output the findings table: Where (file:line) | Severity | Check | Finding | Fix.

Runs automatically before a push the user asked for, inside `/ofa-finish`, and as a release gate next to G1 to G14. `/ofa-prelaunch` covers public-launch safety and `/ofa-agent-scan` covers agent and MCP config; when the branch touches those areas, run them too and merge their findings into the table.

## Level 2: deep dives (`/ofa-audit deep`)

One sub-agent per area, in parallel where the tool allows (sequentially otherwise), each returning findings in the same table with severity S1 to S4:

| Area | What to look for |
|---|---|
| code quality | duplication, dead code, functions doing several jobs, unclear names, error paths swallowed |
| docs drift | README, API docs and comments that no longer match the code; commands in docs that fail |
| language best practices | per language in the repo: PHP, Python, JavaScript and TypeScript, Go, Rust, Java, Ruby, shell, PowerShell, and any other present; idioms, strictness flags, deprecated APIs |
| concurrency | shared mutable state, races, missing locks or transactions, unbounded parallelism |
| resource management | unclosed files, sockets and DB connections, leaks, missing timeouts, unbounded memory |
| test quality | tests that cannot fail, mocks of the thing under test, missing edge cases, flaky timing |
| feature completeness | features in docs or UI with no implementation, TODO paths reachable by users |
| performance | N+1 queries, work in hot loops, missing indexes, oversized payloads |
| bug patterns | off-by-one, null handling, time zones and DST, float money, encoding, path handling |
| design philosophy | drift from the project's own stated principles (AGENTS.md, CONTRIBUTING, ADRs) |
| security | OWASP classes, auth and session, injection, secrets, dependency risk (hand off to `security-master` for S1/S2) |
| UI design | contrast, alignment, repetition, proximity; accessibility basics (hand off to `design-critic` for scoring) |

Deployment target is a parameter: shared hosting, VPS, containers or serverless; check what applies to the one the project uses (file permissions and writable paths, process limits, cold starts, read-only file systems). Never assume a vendor.

## Output

`reports/audit-<unix_ts>.json` with level, verdict, findings and the commands run, then a one-screen summary: verdict, top five fixes, what was not checked and why.
