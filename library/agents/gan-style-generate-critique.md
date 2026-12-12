---
name: gan-style-generate-critique
description: Runs a generator and a separate critic in rounds against a fixed rubric until the work passes or a cap hits; use to raise quality of drafts or code.
category: agents
triggers: [generate and critique, critic loop, generator critic, adversarial review, iterate until good, self refine, red team draft]
agents: [red-team-self, two-pass-review, qa-jury]
---
# Generate, Critique, Revise in Rounds

A generator produces work, an independent critic scores it against a fixed rubric with specific defects, and the generator revises, until all criteria pass or the round limit is reached.

## When to use
- First drafts are reliably mediocre and a review pass usually finds the same kinds of issues.
- Quality criteria can be written down (correctness, coverage, tone, security).
- You can afford two to four times the cost of a single pass.
- You want critique that is not biased by the author's reasoning.

## Steps
1. Write the rubric before generating: 4 to 8 criteria, each pass or fail with a definition. Example for an API handler: validates input, handles not-found, no secrets logged, tests cover errors.
2. Generator brief: task, constraints, rubric, output format.
3. Critic brief in a fresh context: rubric, the output, and the task only, not the generator's notes. Ask for per-criterion pass or fail, the exact location of each defect, and a concrete fix suggestion. Forbid rewriting the whole work.
4. Use executable checks where possible as part of critique: run tests, linters, validators, and include their results.
   ```
   [FAIL] handles not-found: handler.ts:42 returns 500 for missing id
          fix: return 404 with error body
   [PASS] validates input
   ```
5. Revise: generator receives only the failed criteria and defects, fixes them, and must not break passing criteria.
6. Stop rules: all criteria pass, or a round cap (for example 3) is reached, or the critic repeats the same defect twice (escalate to a human), or scores stop improving.
7. Track per round: criteria passed, tokens used. Keep the best-scoring version, not just the last.
8. Spot-check critic accuracy against human review on a sample; adjust the rubric if the critic is too lenient or nitpicks.

## Checks (done when)
- The rubric existed before the first draft.
- The critic ran in fresh context and cited locations for defects.
- The loop ended on a defined stop rule.
- The delivered version is the best-scoring one with its scores shown.

## Pitfalls
- Same context for generator and critic: the critic defends the author. Separate them.
- Vague rubric: endless rounds of taste changes. Define pass and fail.
- No round cap: cost grows with little gain after round 2 or 3.
- Critic rewriting the work: you lose the generator's structure. Ask for defects and fixes only.
