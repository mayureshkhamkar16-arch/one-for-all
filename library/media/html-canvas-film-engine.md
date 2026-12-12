---
name: html-canvas-film-engine
description: Builds a browser canvas film engine where render(t) is a pure function of time, captured frame by frame with Playwright and encoded by ffmpeg.
category: media
triggers: [canvas video, html to video, render canvas frames, playwright frame capture, code film, deterministic animation, export canvas mp4]
agents: [motion-master, speed-engineer]
---
# HTML canvas film engine

A minimal engine that renders any frame on demand from a timeline, so a headless browser can capture a perfect, repeatable video.

## When to use
- Custom generative or typographic films that need full pixel control.
- No React or Remotion in the stack, or you need raw Canvas 2D or WebGL.
- The same page must preview live in a browser and export identical frames.
- Real-time screen capture drops frames or varies between runs.

## Steps
1. Define the contract: the page exposes `window.renderFrame(t)` (t in seconds) that draws synchronously and returns when done, plus `window.film = { fps, duration, width, height }`.
2. Make render pure: state is derived only from `t` and a seeded PRNG (for example mulberry32 seeded from a constant). No `Date.now()`, no `performance.now()`, no accumulation across frames (`x += v` breaks scrubbing).
3. Model a timeline: tracks of keyframes `{ t, value, ease }`; sample with an easing table (easeOutCubic, easeInOutQuad, spring solved analytically). Keep times in seconds, convert with `frame / fps`.
4. Preview mode only: drive `renderFrame(performance.now() / 1000 % duration)` from `requestAnimationFrame`. Export mode never uses rAF.
5. Set the canvas backing store to the exact output size (`canvas.width = 1080; canvas.height = 1920`), `deviceScaleFactor: 1`, and preload fonts then `await document.fonts.ready` before frame 0.
6. Capture with Playwright:
   ```js
   const page = await (await chromium.launch()).newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
   await page.goto(url); await page.evaluate(() => document.fonts.ready);
   for (let f = 0; f < total; f++) {
     await page.evaluate((t) => window.renderFrame(t), f / fps);
     ff.stdin.write(await page.locator('canvas').screenshot({ type: 'png' }));
   }
   ```
7. Pipe into ffmpeg: `ffmpeg -f image2pipe -framerate 30 -i - -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart out.mp4`. Respect backpressure on `stdin.write`.
8. Build audio offline: render the score and SFX with `OfflineAudioContext` (48000 Hz) or a DAW, export WAV, mux with `-map 0:v -map 1:a -c:a aac -b:a 192k -shortest`, then loudnorm to -14 LUFS.
9. For CSS-animated DOM layers, pause and seek with `document.getAnimations().forEach(a => { a.pause(); a.currentTime = t * 1000; })` before each screenshot.

## Checks (done when)
- Capturing twice yields identical per-frame hashes (`ffmpeg -i out.mp4 -f framemd5 -` diff is empty).
- Frame count equals `round(duration * fps)` per ffprobe `nb_frames`.
- Rendering frame 450 alone matches frame 450 of a full sequential run.
- Fonts render identically to the preview (no fallback font in any frame).
- All fonts, images and audio have a licence entry.

## Pitfalls
- `MediaRecorder` or `canvas.captureStream()` record in real time and drop frames; never use them for final output.
- High-DPI screens double the backing store; force `deviceScaleFactor: 1` and explicit canvas size.
- WebGL without `preserveDrawingBuffer: true` can screenshot blank; set it in export mode.
- Image decode is async; await `img.decode()` for every asset before frame 0.
- Writing PNGs to disk for long films eats space; pipe to ffmpeg or use JPEG at quality 95 for drafts only.
