---
description: Generate a psychology-driven color palette for a brief. Returns 5 roles (base, surface, fg, muted, accent) with hex values, WCAG check, and a 2-3 word name.
---

Load `one-for-all`. Follow `references/38-color-psychology.md`.

## Flow

1. **Read the brief** from $ARGUMENTS. If the brief does not include audience + emotion, ask ONE clarifying question and stop:
   - "Who is the audience?" (developers, designers, enterprise, Gen Z, luxury, older users, mass consumer)
   - "What emotion in 3 seconds?" (trust, play, calm, urgency, rebellion, warmth, luxury, authority, speed)

2. **Reject anti-patterns.** Do not generate:
   - Purple-to-blue gradient
   - Neon cyan accent on dark
   - 50 shades of gray only
   - Pure black (#000) base
   - Light-gray text on white body

3. **Select a recipe** from `references/38-color-psychology.md` section 5 that matches audience + emotion. If none matches, compose a new one using section 1 (emotional map) + section 2 (audience choices).

4. **Return a palette block** in this format:

```
## Palette: <2-3 word name>

For: <audience> | Feels: <emotion>

Reference: <primary canon site from reference 37, if any>

| Role | Hex | Use |
|---|---|---|
| base | #xxxxxx | large surfaces, page background |
| surface | #xxxxxx | cards, panels, elevated blocks |
| surface-2 | #xxxxxx | nested elevation, hover states |
| border | #xxxxxx | hairline separators, card edges |
| fg | #xxxxxx | body text, primary content |
| muted | #xxxxxx | secondary text, labels |
| accent | #xxxxxx | CTAs, links, signature moments |
| accent-dim | #xxxxxx | accent hover, disabled state |

## Accessibility

- fg on base: <ratio>:1 (<AA/AAA>)
- muted on base: <ratio>:1 (<AA/AAA>)
- accent on base: <ratio>:1 (<AA/AAA>)
- base on accent (for CTA label): <ratio>:1 (<AA/AAA>)

## Why this palette

<one paragraph: audience fit, emotion fit, what competitor color is NOT used and why, one note on cultural considerations if the audience spans regions>

## Alternatives rejected

- <recipe name>: why this was close but wrong
- <recipe name>: why this was tempting but default

## CSS

:root {
  --base: #xxxxxx;
  --surface: #xxxxxx;
  --surface-2: #xxxxxx;
  --border: #xxxxxx;
  --fg: #xxxxxx;
  --muted: #xxxxxx;
  --accent: #xxxxxx;
  --accent-dim: #xxxxxx;
}
```

5. **If the accent fails WCAG AA** on either base or CTA label text, iterate. Lower the chroma or shift the hue until AA passes. Do not ship a palette that fails accessibility.

## Flags

- `--dark` : force dark base
- `--light` : force light base
- `--warm` : force warm palette (red/orange/yellow family)
- `--cool` : force cool palette (blue/teal/green family)
- `--3` : return 3 alternative palettes side by side, user picks

## Scope

Scope: $ARGUMENTS
