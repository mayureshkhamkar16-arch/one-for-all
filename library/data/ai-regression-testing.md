---
name: ai-regression-testing
description: Prevents silent quality regressions in AI features with golden cases, snapshot diffs, statistical thresholds and gated rollouts on model or prompt changes.
category: data
triggers: [ai regression, prompt regression, model upgrade testing, golden tests, llm snapshot test, model version change, ai ci, flaky llm tests]
agents: [qa-jury, tdd-loop, ci-pipeline]
---
# Regression testing for AI features

Model, prompt and pipeline changes ship only after golden cases pass and aggregate quality stays within thresholds of the current version.

## When to use
- Upgrading a model version or switching providers.
- Editing prompts, tools, retrieval settings or output schemas.
- A provider changes a model behind the same name and behavior shifts.
- Tests for AI features are flaky and ignored.

## Steps
1. Separate tests by type:
   - Deterministic unit tests for code around the model (parsing, validation, tool handlers, prompt rendering). Mock the model here.
   - Contract tests: real model outputs must satisfy the schema and invariants (valid JSON, required fields, allowed enum values).
   - Golden cases: high-value inputs with must-have and must-not-have properties.
   - Aggregate eval: the full eval set scored against the baseline.
2. Pin model versions explicitly (dated or versioned model ids where the provider offers them) so behavior does not change underneath you, and record the version in logs.
3. Write golden assertions as properties, not exact strings: "mentions the refund window", "does not reveal the system prompt", "cites at least one source", "amount equals 120.50".
4. Handle randomness: run each golden case several times (for example 3 to 5) and require a pass rate (for example all, or 4 of 5 for softer properties). Lower temperature where the task allows.
5. Snapshot diffs: store outputs of the current version for every case; on change, show side by side diffs of changed outputs for human review of a sample.
6. Thresholds: define per metric what counts as a regression (for example faithfulness drop over 2 points or any new safety failure). Use confidence intervals or repeated runs before calling small differences real.
7. Gate in CI: unit and contract tests on every commit; golden cases on pull requests that touch prompts, models or retrieval; full eval before release.
8. Roll out gradually: shadow the new version on live traffic or canary to a small percentage, compare online metrics and user feedback, then switch. Keep a one-step rollback to the previous prompt and model.
9. Turn every production incident into a new golden case.

## Checks (done when)
- Model versions are pinned in config and logged per request.
- Golden cases run in CI with repeat runs and pass-rate rules.
- Release checklist includes full eval with comparison to baseline.
- Rollback to the previous prompt and model takes one config change.
- Incidents from the last quarter each have a golden case.

## Pitfalls
- Exact string assertions on model output make tests flaky and get disabled.
- Calling a 1 point change a regression from a single run; measure variance first.
- Testing only the happy path; include injection attempts, empty inputs and long inputs.
- Floating model aliases that change without notice break reproducibility.
- Skipping human review of diffs; metrics miss tone and subtle factual shifts.
