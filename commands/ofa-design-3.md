---
description: Generate three radically different design directions before writing any code. User picks one, then refine. Kills single-shot AI-slop bias.
---

Load `one-for-all`. Run the gallery walkthrough in `references/66-design-galleries-walkthrough.md` first, then follow `references/39-design-anchor-concepts.md` and `references/37-design-craft-canon.md`.

## Flow

1. **Read the brief.** The scope passed in $ARGUMENTS is the brief. If missing, ask ONE clarifying question (audience + emotion) and stop until answered.

2. **Write `.ofa/design-brief.md`** with:
   - audience (one line)
   - emotion needed in 3 seconds (one line)
   - one thing the design must earn (one line)
   - two canon references chosen from `references/37-design-craft-canon.md` (one line each)
   - one anchor concept from `references/39-design-anchor-concepts.md` is NOT chosen yet

3. **Generate THREE radically different concepts.** Each must have:
   - a distinct anchor from `references/39`
   - a distinct palette from `references/38` (never same recipe twice)
   - a distinct typography pairing from `references/40` (never same pair twice)
   - a distinct layout pattern (hero style, section rhythm, interaction anchor)
   - a one-paragraph description of the "feel" in plain English
   - a one-line defense of the anchor choice against the brief

   The three MUST be radically different:
   - A = the safe-expected choice (what a good studio would ship)
   - B = the opposite-direction choice (contrarian, unexpected but defensible)
   - C = the wild-card (risky, could be a hit or a miss; must have an anchor)

   If any two feel like variations of the same idea, regenerate until all three are distinct enough that a user would meaningfully choose between them.

4. **Save each as a mini-brief** at:
   - `.ofa/design-concept-a.md`
   - `.ofa/design-concept-b.md`
   - `.ofa/design-concept-c.md`

   Each file holds: title, anchor sentence, palette (recipe name + 5 hex values), typography (3 font names from `references/40`), layout approach (3-5 sentences), one-screen HTML sketch (rough, not production), feel in two sentences.

5. **Show the user all three.** Side-by-side if the harness allows (markdown table), otherwise sequentially. Ask them to pick one letter (A, B, or C) or request a 4th concept.

6. **Once the user picks**, write the full production draft at `docs/<slug>.html` (or wherever the project needs it), based ONLY on the picked concept.

7. **Run `design-critic` on the draft.** Apply revision orders if verdict is not `approve`. Max 3 rounds.

8. **Run `design-jury` on the approved draft.** Apply top-3 agreed fixes. Re-run critic if verdict is `ship`.

9. **Ship only when:** critic verdict = `approve` AND jury verdict = `ship`.

## Rules

- Never ship a design that was not run through the 3-concept gate.
- Never collapse the three into one hybrid. The user picks ONE, then refine it.
- Never regenerate all three if the user only wants to change one; keep A, B, regenerate C.
- Concepts A, B, C must each have a different ANCHOR from `references/39`. Same anchor across two = fail, regenerate.
- The picked concept is the north star; subsequent critic/jury revisions can tweak surface but not break the anchor.

## Flags

- `--fast` : skip the jury pass (critic only). Use only for internal/prototype drafts.
- `--wild` : require all three to be wild cards; no safe choice A.
- `--one-shot` : skip the 3-concept gate; go directly to critic+jury flow on ONE direction. Discouraged.

## Scope

Scope: $ARGUMENTS

## Cost

- 3 concepts: 3 M-class draft calls (one sketch each)
- 1 full draft: 1 L-class call
- Critic: 1 L-class call per round
- Jury: 1 M-class call (10 personas in one pass) per round
- Total typical cost: ~ 6-8 model calls for a landing page
