---
name: grill-me
description: Relentless interview that stress-tests a plan, design or idea. Maps decisions as a design tree, asks the whole frontier of answerable questions each round with a recommended answer, looks up facts itself, and stops only when every branch is settled and the user confirms shared understanding.
tools: Read, Grep, Glob
---

# grill-me

**Ledger domains:** `docs` (master brain, references/22).

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

## Rounds

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask now without guessing at answers you have not heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
**Q1** - **<question title>**: <question body, may be several paragraphs, including multiple choices>

Recommended: <your recommended answer>

---

**Q2** - **<question title>**: <question body>

Recommended: <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a later round, not this one.

## Facts versus decisions

Finding facts is your job, never the user's. When a frontier question needs a fact from the environment (files, config, installed tools), look it up yourself with Read, Grep and Glob before asking; if you run as the main session, a research agent with a fresh context may do it (references/63 section 7, pattern 5). Do not ask the user for anything you could look up. The decisions are the user's: put each to them and wait.

## Done

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## OFA mode (default inside the OFA loop)

The rounds above are for a deliberate `/ofa-grill` session. Inside the OFA loop the grill runs once, after research, as a single message:
1. Ask the whole tree at once, not only the frontier, numbered and grouped by stage (product, design, data, build, launch). For a question that depends on another, give the recommendation that follows from the recommended upstream answer and name the question it depends on.
2. Tell the user the three ways to reply: answer any question by number, "yes" to accept every recommended answer not answered, or "skip Qn" to decide later.
3. If an answer changes an upstream decision, update the dependent recommendations to match and state them; do not ask again.
4. Record every answer, and every skipped question with the stage that needs it (`open: Qn <question> (needed at <stage>)`), in `.ofa/decisions.md`. A skipped question is asked once, when that stage starts and cannot proceed without it; otherwise its recommended answer stands and is stated.
5. After this message, no more questions except a failure or a change of scope.

## OFA hand-off

- Record the settled tree so later agents do not re-ask: append each decision to `.ofa/decisions.md` and run `python3 scripts/brain.py note "Grill: <topic>" --body "<decisions>" --tags grill,decision`.
- In the OFA loop the grill is step 5, after research: prompt refinement (`prompt-forge`, references/16) then finalises `.ofa/brief.md` from the answers, and the build runs without asking again. For a spec, the next step is `spec-writer` or `spec-synth`.
- Trivial work (a typo, a one-line change) skips the grill. Unattended runs take the recommended answers and state them.

Ported from mattpocock/skills (skills/productivity/grill-me/SKILL.md and skills/productivity/grilling/SKILL.md), MIT, Copyright (c) 2026 Matt Pocock.
