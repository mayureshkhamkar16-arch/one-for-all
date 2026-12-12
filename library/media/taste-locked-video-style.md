---
name: taste-locked-video-style
description: Locks a video series style into machine-readable tokens, reference frames and automated checks so every episode matches the approved look and motion.
category: media
triggers: [video style guide, consistent style, brand motion system, motion tokens, series look, style lock, video template]
agents: [motion-master, design-master, design-critic]
---
# Taste-locked video style

An approved look and feel captured as data plus golden frames, so any editor, renderer or AI step produces on-style output and drift is caught automatically.

## When to use
- A series, channel or brand produces many videos by different people or tools.
- Style drifts between episodes (fonts, colors, easing, sound).
- Templated rendering (Remotion, canvas, Manim) needs shared design values.
- AI-generated shots must match a defined aesthetic.

## Steps
1. Collect and approve 5 to 10 reference frames and 2 to 3 reference clips that define the look; record why each was chosen.
2. Write a `style.json` token file consumed by every renderer:
   ```json
   { "color": { "bg": "#0F1115", "fg": "#F4F1EA", "accent": "#FF5A36" },
     "type": { "display": "Inter Tight 800", "body": "Inter 500", "minPx916": 48 },
     "motion": { "fps": 30, "dur": { "sm": 10, "md": 18, "lg": 28 },
                 "ease": { "enter": [0.16, 1, 0.3, 1], "exit": [0.7, 0, 0.84, 0] } },
     "transitions": ["cut", "push"], "grain": 0.04, "loudnessLufs": -14 }
   ```
3. Add the rules tokens cannot hold: composition grid, safe zones per aspect ratio, caption style, logo usage, SFX palette list, music mood, forbidden moves (for example no spin transitions, no drop shadows).
4. Build components from tokens only: title card, lower third, caption block, chart, end card. No hardcoded colors or durations in scenes.
5. Golden frames: render fixed test compositions at known frames and store them; in CI re-render and compare with SSIM, for example `ffmpeg -i new.png -i golden.png -lavfi ssim -f null -`, failing under an agreed threshold (such as 0.98).
6. Style lint: a script that scans scene code for literal hex colors, font names or durations not from tokens.
7. For AI-generated shots, include the reference frames and a fixed style prompt block; reject outputs off palette by measuring dominant colors.
8. Version the style (`style v2.1`), keep a changelog, and update golden frames only with design approval.

## Checks (done when)
- All renderers read the same `style.json`; lint finds no literal style values in scene code.
- Golden-frame comparison passes in CI for every template.
- A side-by-side of three episodes shows consistent type, color, motion and sound.
- Fonts and music in the style have licences covering the whole series.
- The style version is recorded in each export's metadata or delivery notes.

## Pitfalls
- A style guide as a PDF only; humans and tools drift without tokens and checks.
- Updating golden frames to make CI pass without review hides drift.
- Too many allowed variants; limit choices so the look stays distinct.
- Fonts licensed per seat or per project may not cover a whole series; check before locking.
