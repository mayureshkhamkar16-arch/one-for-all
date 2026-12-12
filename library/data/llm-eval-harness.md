---
name: llm-eval-harness
description: Builds an LLM evaluation harness with a versioned test set, graders, baselines and CI runs so prompt, model and retrieval changes are measured.
category: data
triggers: [llm eval, evaluation harness, prompt testing, llm as judge, eval set, model comparison, grading rubric, ai quality]
agents: [ai-engineering-master, qa-jury, test-swarm]
---
# LLM evaluation harness

A repeatable harness that scores every prompt, model or pipeline change on the same versioned cases and blocks regressions.

## When to use
- Shipping or changing an LLM feature (prompt, model, temperature, retrieval, tools).
- Comparing models or providers for a task.
- Quality complaints with no way to measure them.
- Before cost reductions that might reduce quality.

## Steps
1. Define what good means for the task in a short rubric: correctness, faithfulness to sources, format compliance, tone, safety, and refusal when appropriate.
2. Build the dataset: 50 to 300 cases from real traffic (anonymized), edge cases, known past failures and adversarial inputs (prompt injection, out-of-scope requests). Store as JSONL with `id`, `input`, `expected` or `reference`, and `tags`. Version it in the repo.
3. Split a development set for iteration and a held-out test set you check rarely, to avoid overfitting prompts to the eval.
4. Choose graders per criterion, cheapest reliable first:
   - Code checks: exact match, regex, JSON schema validation, numeric tolerance, citation ids exist.
   - Reference comparison: similarity to a reference answer for open text.
   - Model-graded (LLM as judge): a rubric with discrete scores and required reasoning, judging one criterion at a time.
5. Calibrate the judge: have humans grade 50 or more outputs and measure agreement with the judge; revise the rubric until agreement is acceptable. Re-check after changing the judge model.
6. Run harness: fixed model settings, record model id, prompt version, dataset version, outputs, scores, tokens, latency and cost per case. Run repeated samples for non-deterministic outputs and report mean and spread.
7. Report per tag (language, task type, difficulty), not only an overall average, and diff against the baseline run case by case.
8. CI: run a fast subset on every prompt or pipeline pull request; run the full set nightly and before releases. Fail when key metrics drop beyond a threshold.
9. Feed production: sample live traffic for review, add new failure cases to the dataset with tags.
10. Keep secrets out of the dataset and logs; read API keys from env (`<API_KEY>`).

## Checks (done when)
- Dataset and rubric are versioned in the repo.
- Judge agreement with human grades is measured and recorded.
- Each run stores model id, prompt version, dataset version and per-case results.
- CI blocks merges on regression beyond the agreed threshold.
- Results are reported per tag with comparison to baseline.

## Pitfalls
- Tiny or synthetic-only datasets that do not reflect real inputs.
- Uncalibrated LLM judges that favor longer or more confident answers; use rubrics and check agreement.
- Using the same model as generator and judge without checking self-preference bias.
- Optimizing on the test set until it no longer predicts production quality.
- Averages hiding regressions in important slices; always look per tag and at worst cases.
