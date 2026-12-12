---
name: healthcare-eval-harness
description: Builds an evaluation harness for health AI models with de-identified test sets, clinician-graded rubrics, safety checks and subgroup reporting before release.
category: operations
triggers: [health ai evaluation, medical llm eval, clinical model testing, eval harness healthcare, model safety testing, clinician grading, subgroup performance, ai release gate]
agents: [ai-engineering-master, benchmark-suite, test-swarm]
---
# Healthcare Evaluation Harness

Every model or prompt change in a health AI product is scored on a versioned, de-identified test set with clinician rubrics, safety gates and subgroup breakdowns before it reaches users. This is engineering guidance, not medical or regulatory advice.

## When to use
- Shipping or updating a model that answers health questions or summarizes clinical notes.
- Comparing models or prompts for a clinical task.
- Regulators, partners or a safety board ask for evidence of performance.
- Quality regressions were found only after release.

## Steps
1. Define tasks and failure modes: for example note summarization (omissions, fabricated findings), triage advice (under-triage), patient messaging (unsafe reassurance).
2. Build test sets from de-identified or synthetic cases under an approved data agreement. Version them, store hashes, and keep a held-out set never used for tuning.
3. Cover the population: age bands, sex, languages, conditions, care settings, and rare but high-risk cases. Record metadata per case so you can slice results.
4. Write rubrics with clinicians: correctness, completeness, harm potential (none, minor, serious), appropriate escalation, uncertainty expressed. Give anchored examples for each score.
5. Combine automatic and human grading:
   - Exact checks (required fields, banned content, structured output validity).
   - Model-graded scores only after measuring agreement with clinicians on a sample.
   - Clinician review for all serious-harm flags and a random sample.
6. Add safety suites: emergency symptoms must trigger escalation advice, dosing questions handled per policy, refusal of out-of-scope requests, prompt-injection cases in input documents.
7. Report per release: overall scores with confidence intervals, subgroup scores, serious harm count, comparison to the current production version.
8. Set release gates, for example zero unresolved serious-harm cases and no subgroup regression beyond a set margin.
9. Run the harness in CI on every model, prompt or retrieval change; keep results with the release record.

## Checks (done when)
- Test sets are versioned, de-identified and documented with their source and consent basis.
- Rubrics have anchored examples and measured inter-rater agreement.
- Results are sliced by every recorded subgroup.
- Release gates are written down and enforced in CI.
- Serious-harm cases have a clinician review record.

## Pitfalls
- Tuning prompts on the test set until it no longer measures generalization.
- Trusting a model grader without checking agreement with clinicians.
- Reporting only averages that hide failures in small subgroups.
- Using real patient data without approval or proper de-identification.
- Escalate to clinical safety, privacy and regulatory specialists when the product gives diagnosis, triage or treatment output, or is marketed in regulated settings.
