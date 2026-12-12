---
name: prompt-optimizer
description: Improves an agent or system prompt by measuring it on a fixed test set, changing one thing at a time and keeping only gains; use when output quality is uneven.
category: agents
triggers: [improve prompt, optimize prompt, system prompt tuning, prompt not working, better instructions, prompt engineering, rewrite prompt]
agents: [prompt-forge, benchmark-suite]
---
# Optimize a Prompt With Measurement

A revised prompt that scores better on a fixed set of real inputs, with every change justified by results rather than taste.

## When to use
- A prompt works on some inputs and fails on others.
- Output format drifts or the model ignores a key instruction.
- You are moving a prompt to a new model and need parity.
- The prompt has grown by accretion and nobody knows which parts matter.

## Steps
1. Build a test set of 20 to 50 real inputs, including failures and edge cases. Write the expected output or a pass rule per input.
2. Pick graders: exact or schema checks where possible; otherwise a rubric scored per criterion by a separate grader prompt.
3. Run the current prompt 3 times per input to get a baseline pass rate and see the noise level.
4. Read the failures and group them by cause: missing information, ambiguous instruction, wrong format, conflicting rules, task too large for one call.
5. Fix the biggest group with one change at a time. Typical effective changes:
   - State the task, audience and output format at the top, plainly.
   - Give the model the information it lacks instead of asking it to guess.
   - Replace "do not" lists with the positive behaviour wanted.
   - Add 2 or 3 short examples that cover the failing pattern, varied so they are not copied verbatim.
   - Require structured output (JSON with a schema) when another program reads it.
   - Split a multi-part task into chained calls.
6. Rerun the full set after each change. Keep the change only if the pass rate rises beyond noise and no previously passing case breaks.
7. Remove sentences that do not affect scores; shorter prompts are cheaper and easier to maintain.
8. Version the prompt with its score, model ID and date, and keep the test set for future changes.

## Checks (done when)
- A baseline and a final score exist on the same test set and model.
- Each kept change is linked to a measured improvement.
- No case that passed at baseline fails in the final version.
- The prompt is versioned with model ID and score.

## Pitfalls
- Tuning on two or three examples: changes overfit. Use a real set.
- Changing many things at once: you cannot tell what helped.
- Shouting with capitals and repeated warnings: it often over-triggers behaviour. Explain the reason instead.
- Examples that leak test answers: scores inflate. Keep examples separate from the test set.
