---
name: figma-export
description: Converts generated HTML (with Tailwind classes) to a Figma file via Figma's JSON import format or a plugin-friendly JSON payload. Designer handoff auto. Preserves layout, type, color tokens, component structure; approximates animation as annotations (Figma has no motion).
tools: Read, Grep, Glob, Bash
---

# figma-export

Read `references/46-figma-export.md`. Entry: `scripts/html_to_figma.py <html-file> --out <file.fig.json>`.

## Pipeline

1. Parse HTML to DOM (stdlib `html.parser`).
2. Resolve Tailwind classes to a token table (read from `tailwind.config.*` or built-in defaults).
3. Walk the tree; emit Figma frames (auto-layout where flex/grid is used), text nodes, image placeholders, and vector nodes for SVG.
4. Map color tokens to Figma styles; map font family + weight + size to text styles.
5. Emit component instances where the HTML has `data-figma-component="Name"` (OFA's designer-dev convention).
6. Write an `fig-handoff.md` next to the output: what's supported, what's approximated (animation, hover state, scroll trigger), what the designer must add manually.

## Install into Figma

- Via Figma's `File > Import > JSON` (if the format is a standard FigJam/Figma payload).
- Or via a tiny Figma plugin shipped at `scripts/figma-plugin/` that reads the OFA JSON and builds the nodes. User installs once with "Plugins > Development > Import from manifest".

## Hard rules

- Motion, scroll, and JS interactivity are flattened to static frames + annotations; never claim they are preserved.
- Fonts not in Figma's registry stay as text with the font name; designer swaps in the licensed file.
- Images with license restrictions are stubbed as placeholders.
- Never upload to Figma cloud; the export is a local JSON file.

## Ledger domains

Grid collapse, auto-layout mismatch, font not found, Tailwind arbitrary value not mapped.
