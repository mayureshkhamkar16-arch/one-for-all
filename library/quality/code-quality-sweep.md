---
name: code-quality-sweep
description: Runs a repo-wide sweep for lint errors, complexity, duplication, type gaps and smells, then fixes the worst hotspots in small safe batches.
category: quality
triggers: [code quality, quality sweep, clean up code, lint everything, complexity, duplication, code smells, tech debt sweep]
agents: [slop-guard, language-reviewer, deep-modules]
---
# Code quality sweep

A measured pass over the codebase finds the worst quality hotspots by tool output and change frequency, fixes them in reviewable batches without changing behavior, and locks gains in with CI rules.

## When to use
- Before starting major feature work on a messy area.
- After a period of rushed or agent-generated changes.
- Quarterly hygiene, or when lint warnings number in the hundreds.
- Preparing a codebase for new maintainers.

## Steps
1. Baseline the numbers and save them:
   ```bash
   npx eslint . -f json -o eslint.json        # or: ruff check . --statistics
   npx tsc --noEmit                           # or: mypy src
   npx jscpd src --min-lines 10               # duplication
   radon cc -s -n C src                       # Python complexity rank C or worse
   gocyclo -over 15 .                         # Go complexity
   ```
2. Combine with churn to find hotspots: files that are both complex and frequently changed are the best targets. `git log --format= --name-only --since=6.months | sort | uniq -c | sort -rn | head -30`.
3. Pick the top 5 to 10 hotspots. Ignore stable, rarely touched code even if ugly.
4. Make sure each hotspot has tests covering its current behavior. Add characterization tests first where missing.
5. Fix in batches by category, one category per PR:
   - Auto-fixable lint and formatting (`eslint --fix`, `ruff check --fix`, `ruff format`, `gofmt -w`).
   - Type holes: replace `any`, untyped dicts, unchecked casts.
   - Long functions: extract well-named helpers; aim for functions that fit on one screen.
   - Duplication: merge copies only when they change for the same reason.
   - Dead code and unused exports.
   - Error handling: swallowed exceptions, empty catch blocks.
6. Keep each PR behavior-preserving and small enough to review in 15 minutes. No feature changes mixed in.
7. Lock in gains: turn fixed rules from warning to error, add `--max-warnings 0`, set complexity limits for new code.
8. Rerun the baseline commands and record before and after numbers in the final PR.

## Checks (done when)
- Baseline and final metrics are recorded side by side.
- Top hotspots have reduced complexity or duplication and full test coverage of their behavior.
- All tests pass and no behavior change was introduced (no test expectations edited except to fix wrong tests, called out explicitly).
- CI now fails on the rule categories that were cleaned up.
- No lint rule was disabled globally to reduce the count.

## Pitfalls
- One giant formatting plus refactor PR nobody can review. Separate mechanical changes from manual ones.
- Refactoring untested code. Add characterization tests first.
- Polishing cold code nobody touches. Prioritize by churn.
- Abstracting duplicated code that only looks the same. Wrong abstractions cost more than duplication.
- Disabling rules or adding blanket ignores to hit a number.
