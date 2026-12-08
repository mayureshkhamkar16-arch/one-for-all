---
description: Run the 10-persona design jury on any HTML/CSS file. Returns per-persona scores, dissent map, top 3 agreed fixes, and a ship/revise/rethink verdict.
---

Load `one-for-all`. Invoke `design-jury` agent (defined in `agents/design-jury.md`).

## Flow

1. **Read the target file** from $ARGUMENTS. Must be an HTML, CSS, or compiled design output. If a URL is passed and the environment allows network, fetch it.

2. **Read the brief** from `.ofa/design-brief.md` if present, so audience weighting can apply (see design-jury.md audience override section).

3. **Call `design-jury` agent.** It runs all 10 personas in one pass:
   - The Brutalist Designer
   - The Maximalist Art Director
   - The Accessibility Advocate
   - The Gen Z User
   - The Enterprise Buyer
   - The Awwwards Judge
   - The Developer-Dev-Tool User
   - The 60-Year-Old User
   - The Product Manager
   - The Designer-Dev Hybrid

4. **Save report** to `.ofa/design-jury-<timestamp>.md`.

5. **Print the summary** in the harness:
   - Scores table
   - Dissent map (who loved it, who hated it, biggest split)
   - Top 3 agreed fixes
   - Verdict: ship / revise / rethink

## Flags

- `--weight <audience>` : apply 2x weighting to the matching personas. Values: developers, enterprise, gen-z, designers.
- `--loop` : if verdict is `revise` or `rethink`, auto-apply the top 3 fixes via `design-master` and re-run jury (max 3 rounds).
- `--silent` : write the report only, do not print in the chat.

## When to use

- After any new design output (always run before shipping).
- When the design-critic says `approve` but you want a real-audience sanity check.
- When comparing two drafts of the same design: run jury on both, compare averages.

## Target

Target: $ARGUMENTS

## Cost

One jury run = one M-class call (all 10 personas in a single prompt with the design file as input). If `--loop` is passed, plus 1 L-class `design-master` call per revision round.
