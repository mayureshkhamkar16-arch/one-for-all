---
name: council-of-models
description: Gets independent answers from several models or prompts, compares them, and resolves disagreement with evidence; use for high-stakes or ambiguous decisions.
category: agents
triggers: [multiple models, second opinion, model council, ensemble answers, compare llm answers, cross check with another model, consensus]
agents: [council, model-router, source-verifier]
---
# Convene a Council of Models

Several independent model answers to the same question are compared point by point, and the final answer keeps what is supported by evidence, not what is merely popular.

## When to use
- A decision is costly to get wrong (architecture choice, security finding, data migration plan).
- The question is ambiguous and one model's framing may miss options.
- You suspect a single model is confidently wrong.
- You want a reviewer independent of the author model.

## Steps
1. Write one precise brief: question, context, constraints and the required output format (for example: answer, key reasons, risks, confidence, what would change your mind).
2. Choose 3 members that differ: different model families or providers, or the same model with different role prompts (for example advocate, skeptic, operator). Diversity matters more than count.
3. Run each member independently, in fresh context, without seeing the others. Use the same brief and format.
4. Extract claims from each answer into a table: claim, which members made it, evidence offered.
   ```
   | claim                       | A | B | C | evidence           |
   | queue needed for retries    | x | x |   | load test 2026-11  |
   | schema change is reversible |   |   | x | none given         |
   ```
5. Classify: agreed (all), majority, unique, and contradicted. Agreement is a signal, not proof.
6. Resolve contradictions with evidence: run a test, read the docs, check the data, or ask each member to respond to the specific counterpoint once.
7. Check unique points: a single member often spots the real risk. Keep it if evidence supports it.
8. Synthesize the final answer with reasons, the dissent that remains, and confidence. Name what was verified versus inferred.
9. Record cost and time; use the council only where the decision value justifies it.

## Checks (done when)
- Members ran independently with the same brief.
- A claim table shows agreement, unique points and contradictions.
- Each contradiction was resolved by evidence or listed as open.
- The final answer states remaining dissent and confidence.

## Pitfalls
- Showing members each other's answers first: they converge and independence is lost.
- Majority vote as truth: three models can share the same wrong training data. Verify.
- Using near-identical members: you get the same answer three times at triple cost.
- Using a council for routine questions: cost rises with no benefit.
