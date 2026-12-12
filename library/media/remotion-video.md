---
name: remotion-video
description: Builds React-based videos with Remotion where every frame derives from useCurrentFrame, then renders H.264 with locked props, fonts and audio.
category: media
triggers: [remotion, react video, programmatic video, video from code, data driven video, render mp4 from react, templated video]
agents: [motion-master, creative-studio]
---
# Remotion video

A Remotion project whose compositions are pure functions of the frame number, rendered to a delivery MP4 from the CLI or a server.

## When to use
- Templated or data-driven videos (many variants from JSON props).
- Motion graphics where the team already writes React and TypeScript.
- Captioned social clips, product promos, changelog or stats videos.
- You need server-side or batch rendering with the same output every run.

## Steps
1. Scaffold: `npx create-video@latest`, then `npx remotion studio` to preview. Check the Remotion licence: free for individuals, non-profits and for-profit companies with up to 3 employees; larger companies need a company licence.
2. Register each `<Composition id="Promo" component={Promo} durationInFrames={900} fps={30} width={1080} height={1920} defaultProps={...} />` in `Root.tsx`. Use `calculateMetadata` when duration depends on props (for example VO length).
3. Drive all motion from time: `const frame = useCurrentFrame(); const { fps } = useVideoConfig();` then `interpolate(frame, [0, 15], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })` or `spring({ frame, fps, config: { damping: 200 } })`.
4. Never use `Math.random()`, `Date.now()` or CSS transitions; use `random('seed-string')` from `remotion` and frame math. CSS `@keyframes` will not be in sync with frame capture.
5. Sequence with `<Sequence from={30} durationInFrames={60}>`, `<Series>`, and `@remotion/transitions` (`TransitionSeries`, `fade()`, `linearTiming({ durationInFrames: 15 })`).
6. Load assets with `staticFile()`; use `<OffthreadVideo>` for footage and `<Img>` for images so rendering waits for them. For fonts use `@remotion/google-fonts` `loadFont()` or `delayRender`/`continueRender` around a `FontFace` load.
7. Add audio with `<Audio src={staticFile('vo.wav')} />`; drive volume with a frame callback for ducking: `volume={(f) => interpolate(f, [0, 10], [0, 0.25])}`.
8. Validate props with a zod schema on the composition so bad data fails before render.
9. Render: `npx remotion render src/index.ts Promo out/promo.mp4 --codec=h264 --crf=18 --props=./props.json`. Use `--frames=0-89` for spot checks and `npx remotion still` for poster frames.
10. Post-process audio loudness with ffmpeg `loudnorm` (two-pass, I=-14, TP=-1.5) and remux with `-c:v copy -movflags +faststart`.

## Checks (done when)
- Rendering the same props twice gives identical MD5 for frames 0, middle and last.
- `ffprobe` shows h264, `yuv420p`, the composition size and fps, and `moov` before `mdat` (faststart).
- No console warnings about `delayRender` timeouts or missing assets in the render log.
- Captions and key text sit inside 9:16 safe zones on a phone overlay screenshot.
- Every font, image, video and audio file has a licence row in the asset ledger.

## Pitfalls
- `extrapolateRight` left unclamped makes values run past targets; clamp by default.
- Heavy `<Video>` (non-offthread) causes frame mismatches; prefer `<OffthreadVideo>`.
- Remote images without `delayRender` render blank on slow networks; bundle assets locally.
- `--concurrency` too high on small machines causes timeouts; tune it rather than raising timeouts.
- Spring durations are implicit; use `measureSpring` or `durationInFrames` in `spring()` so sequences do not get cut mid-settle.
