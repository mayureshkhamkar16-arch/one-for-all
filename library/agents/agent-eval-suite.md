---
name: agent-eval-suite
description: Builds a repeatable eval suite of real tasks, graders and pass-rate tracking for an agent; use before changing prompts, tools or models.
category: agents
triggers: [agent evals, eval suite, benchmark agent, regression tests for agent, pass rate, llm evals, grade agent output]
agents: [benchmark-suite, ai-engineering-master, test-swarm]
---
# Build an Agent Eval Suite

A versioned set of tasks with automatic graders that reports pass rate, cost and latency per change, so prompt and model edits are measured, not guessed.

## When to use
- You are about to change a system prompt, tool, or model and need to know if it got worse.
- Stakeholders ask "is the agent good enough?" and you have no number.
- Bugs found in production keep coming back after fixes.
- You are choosing between two models or two agent designs.

## Steps
1. Collect 30 to 100 tasks from real usage: successful runs, failed runs, and edge cases from bug reports. Strip personal data. Each task gets an ID, input, fixtures (files, mock API responses) and a grader.
2. Choose the cheapest reliable grader per task, in this order:
   - Exact or structural match (JSON schema, regex, field equality).
   - Executable check (run tests, query the resulting database, diff files).
   - Rubric graded by a separate model with a fixed prompt, scoring each criterion 0 or 1 with a quoted reason.
3. Store tasks as data, not code, for example `evals/tasks/*.yaml` with `id`, `input`, `fixtures`, `grader`, `tags`.
4. Run each task in an isolated sandbox (fresh temp dir or container) so runs cannot affect each other. Mock external APIs to keep results stable.
5. Run each task N times (3 to 5) because outputs vary. Record pass@1 (mean pass rate) and pass^k (all k runs pass) for reliability.
6. Record per run: pass or fail, tokens in and out, cost, wall time, turns, stop reason. Write results to a JSON or CSV file keyed by git commit and model ID.
7. Compare against the stored baseline. Flag any task that went from passing to failing, and any total drop larger than the noise you measured by running the baseline twice.
8. Wire it into CI for prompt, tool and config changes; run a fast subset (10 tasks) on every change and the full set nightly or before release.
9. Every production bug becomes a new task before the fix lands.

## Checks (done when)
- At least 30 tasks exist with graders, and every grader was hand-verified on one pass and one fail case.
- Results include pass rate, cost and latency per task and in total.
- Baseline noise is measured so regressions are judged against it.
- CI runs the fast subset on prompt or tool changes and blocks on clear regressions.

## Pitfalls
- Only happy-path tasks: the suite passes while users suffer. Include known failures and adversarial inputs.
- Model-graded everything: graders drift and agree with fluent wrong answers. Use executable checks where possible.
- Single runs per task: noise looks like regression. Repeat and compare rates.
- Eval data leaking into prompts as examples: scores inflate. Keep eval tasks out of few-shot examples.
- Never refreshing tasks: usage shifts. Add new real cases each month.
