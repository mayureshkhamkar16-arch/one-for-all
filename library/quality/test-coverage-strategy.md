---
name: test-coverage-strategy
description: Sets a risk-based test coverage strategy with the right mix of unit, integration and e2e tests, measured gaps and enforced thresholds in CI.
category: quality
triggers: [test coverage, coverage strategy, coverage threshold, what to test, test pyramid, untested code, coverage report, coverage gaps]
agents: [test-swarm, qa-jury, ci-pipeline]
---
# Test coverage strategy

Coverage effort goes where failures cost the most, the gaps that matter are known and tracked, and CI stops coverage from silently sliding down.

## When to use
- Starting a test plan for a new service or a legacy codebase with few tests.
- A coverage number exists but nobody trusts it to mean safety.
- Deciding whether to add unit, integration or e2e tests for a feature.
- Setting or raising coverage gates in CI.

## Steps
1. Rank modules by risk: money, auth, data writes, migrations and external integrations first; formatting and glue code last. Combine with change frequency from `git log --format= --name-only | sort | uniq -c | sort -rn | head -30`.
2. Choose the layer per risk: pure logic in unit tests; database, queue and HTTP boundaries in integration tests with real dependencies (containers); 5 to 15 critical journeys in e2e.
3. Measure current coverage with branch coverage, not just lines:
   ```bash
   npx vitest run --coverage            # coverage.provider v8 or istanbul
   npx jest --coverage
   pytest --cov=src --cov-branch --cov-report=term-missing
   go test -coverprofile=cover.out ./... && go tool cover -func=cover.out
   ```
4. Read the uncovered lines in high-risk files, not the overall percentage. List missing cases: error branches, boundary values, permission denied paths.
5. Write tests for the listed gaps, highest risk first.
6. Set thresholds as a ratchet: start at the current value, raise as you go. Examples: Jest `coverageThreshold.global.branches`, Vitest `coverage.thresholds`, pytest `--cov-fail-under=80`.
7. Set stricter per-path thresholds for critical folders (for example 90 percent branches on `src/billing/`) and looser ones for UI glue.
8. Gate new code with diff coverage in PRs: new or changed lines should meet a target (often 80 percent) even if legacy totals are lower.
9. Exclude only generated code, vendored code and trivial entry points, listed explicitly in config with a reason.
10. Review quarterly: any production bug in a covered area means tests executed the code without checking the right outcome. Consider mutation testing there.

## Checks (done when)
- A written risk map lists top modules and the test layer chosen for each.
- Branch coverage is reported in CI on every PR.
- Thresholds fail the build when coverage drops, global and for critical paths.
- High-risk modules have their error and boundary branches covered.
- Exclusions are explicit and justified in config.

## Pitfalls
- Chasing 100 percent line coverage on low-risk code while billing has untested error paths. Risk first.
- Tests that execute code without assertions inflate coverage. Coverage proves execution, not correctness.
- Counting e2e coverage as unit coverage. E2e runs a line but rarely checks its edge cases.
- Setting a high threshold once on a legacy repo, which teams then bypass. Ratchet up gradually.
- Excluding hard files from coverage to make the number look better.
