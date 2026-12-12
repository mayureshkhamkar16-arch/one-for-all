---
name: manim-explainer-video
description: Builds math and technical explainer videos with Manim Community, timed to voiceover and rendered deterministically at a locked resolution and frame rate.
category: media
triggers: [manim, math animation, equation animation, 3blue1brown style, technical explainer, animate a proof, graph animation]
agents: [motion-master, creative-studio]
---
# Manim explainer video

A scene-per-idea Manim Community project that renders the same frames every run, synced to narration, and exports a delivery-ready MP4.

## When to use
- Explaining equations, algorithms, graphs, geometry or data structures step by step.
- You need exact, reproducible vector animation rather than hand-keyed motion.
- Narration drives pacing and each visual beat must land on a spoken phrase.
- Delivery to YouTube (16:9) or Shorts and Reels (9:16) from one codebase.

## Steps
1. Install: `python -m venv .venv && pip install manim` (Manim Community, not the older 3b1b manimgl). Install a LaTeX distribution only if you use `Tex`/`MathTex`; `Text` uses Pango and needs none. Run `manim checkhealth`.
2. Write the script first: one idea per scene, about 150 spoken words per minute. Split into beats and name each beat as a method or a scene class.
3. Lock output in `manim.cfg` at the project root:
   ```
   [CLI]
   frame_rate = 30
   pixel_width = 1920
   pixel_height = 1080
   background_color = #0F1115
   ```
   For 9:16 set 1080 by 1920 and keep text inside the safe zone (out of the top 250 px, bottom 400 px, right 160 px).
4. Build scenes from primitives: `MathTex`, `Axes`, `NumberPlane`, `VGroup`. Animate with `self.play(Write(eq), run_time=1.5)`, `TransformMatchingTex(a, b)` for algebra steps, `ReplacementTransform` for shape changes, `ValueTracker` plus `always_redraw` for live values.
5. Keep frames a pure function of time: no `random` without `random.seed(...)` and `np.random.seed(...)` at the top, no wall-clock reads, no network fetches during render.
6. Sync narration with the `manim-voiceover` plugin: subclass `VoiceoverScene`, wrap beats in `with self.voiceover(text="...") as tracker:` and pass `run_time=tracker.duration`. Without the plugin, record VO first, measure each line with ffprobe, and hardcode `run_time` and `self.wait()` values.
7. Iterate at low quality: `manim -pql scenes.py Intro`. Use `-s` to save only the last frame for layout checks.
8. Final render: `manim -qh scenes.py Intro Derivation Outro` (1080p60 preset; `-q` overrides the cfg frame rate, so add `--fps 30` to keep 30), or `--resolution 1080,1920 --fps 30` for vertical. Add `--disable_caching` for the final pass so stale partial movies never leak in.
9. Concatenate scene outputs from `media/videos/<file>/<quality>/` with the ffmpeg concat demuxer, mux VO and music, then normalize to -14 LUFS for social or keep -14 to -16 for YouTube.
10. Encode delivery: `-c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart -c:a aac -b:a 192k -ar 48000`.

## Checks (done when)
- Two clean renders produce byte-identical frame hashes for a sampled frame (`ffmpeg -ss 5 -i out.mp4 -frames:v 1 -f md5 -`).
- `ffprobe` reports the locked width, height, frame rate and `yuv420p`.
- Every narrated term appears on screen within 0.5 s of being spoken.
- Integrated loudness is within 1 LU of target and true peak at or below -1 dBTP.
- Fonts and any third-party SVGs or music are listed with their licence in the asset ledger.

## Pitfalls
- Mixing manimgl tutorials with Manim Community: APIs differ (`ShowCreation` vs `Create`). Pin the version in `requirements.txt`.
- LaTeX errors hide in the log; render one `MathTex` alone with `-ql` to see the real TeX error.
- Text too small: at 1080p keep body text at least 36 px equivalent; Manim `font_size` 36 to 48 reads on phones.
- Long scenes re-render from scratch on one change; split into short scenes and rely on the partial-movie cache while iterating.
- Transforming unrelated mobjects makes mush; use `TransformMatchingTex` with substrings or fade out and in.
