---
description: Audit an HTML/CSS/UI file for AI-design slop, run the critic + jury, apply ordered fixes. Works on the agent's own previous output or any file.
---

Load `one-for-all`. Follow `references/36-design-anti-patterns.md`, `references/37-design-craft-canon.md`, `references/38-color-psychology.md`, and `references/40-typography-pairings.md`.

## Flow

1. **Audit the target** (file, folder, or URL passed in $ARGUMENTS).
   - Grep the file against every pattern in `references/36-design-anti-patterns.md`.
   - List each hit with file + line + pattern number + one-line description.
   - Count patterns found.

2. **Decide route:**
   - 0-2 patterns: not slop. Report "clean" with the two findings and stop.
   - 3-6 patterns: slop-light. Apply targeted fixes (next steps).
   - 7+ patterns: slop-heavy. Recommend `/ofa-design-3` for a full rebuild instead of patching.

3. **For slop-light (3-6 patterns):** Call `design-master` with the file and the slop list. It applies ordered fixes:

   Order of passes:
   1. Kill gradient-text, neon-accent, purple-blue slop. Use a palette from `references/38` recipe set.
   2. Swap font stack if Inter+Tailwind default. Use a pair from `references/40`.
   3. Delete bento-grid, three-column-cards, carousel if they are not earned.
   4. Rewrite generic copy ("Powerful. Simple. Fast.") to specific voice.
   5. Replace Lucide icons + Shadcn default chrome with custom or none.
   6. Fix layout: left-align, break center-everything, add one unexpected asymmetry.
   7. Add ONE craft moment (motion, interaction, art) that earns a screenshot.
   8. Verify WCAG AA on body + CTA pairs.

4. **Run `design-critic`** on the patched file. Apply revision orders if verdict is not `approve`. Max 3 rounds.

5. **Run `design-jury`** on the critic-approved draft. Apply top-3 agreed fixes.

6. **Report** at the end:
   - slop patterns removed (count)
   - files touched (list)
   - critic score before vs after
   - jury average before vs after
   - any remaining slop and the defense for keeping it

## Flags

- `--fast` : skip the jury (critic only).
- `--audit-only` : report slop count and verdict; do not patch. Use this to decide between patching and rebuilding.
- `--rebuild` : skip the patch route; always go to `/ofa-design-3` rebuild. Use when the file is beyond saving.

## When to patch vs rebuild

Patch: same anchor idea is defensible, the slop is surface (colors, fonts, copy).
Rebuild: no anchor idea was committed, the layout itself is the slop, or the client pivoted the brief.

## Target

Target: $ARGUMENTS
