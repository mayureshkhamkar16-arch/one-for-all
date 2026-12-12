---
name: three-js-motion-scene
description: Builds three.js 3D motion scenes driven by a time parameter, with deterministic animation, correct color management and frame capture for video export.
category: media
triggers: [three.js video, 3d animation web, webgl render video, gltf animation, 3d product animation, three js motion, render three.js to mp4]
agents: [motion-master, speed-engineer]
---
# three.js motion scene

A WebGL scene where every frame is computed from time t, so it previews live in a browser and exports frame-perfect to MP4.

## When to use
- 3D product spins, logo extrusions, data sculptures or abstract loops for video.
- Reusing web 3D assets (glTF) in a motion piece without Blender.
- Code-driven 3D inside Remotion or a canvas film engine.
- Interactive and video versions of the same scene.

## Steps
1. Renderer setup for capture: `new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true })`, `renderer.setPixelRatio(1)`, `renderer.setSize(1920, 1080, false)`, `renderer.outputColorSpace = THREE.SRGBColorSpace`, a tone mapping such as `THREE.ACESFilmicToneMapping` or `THREE.AgXToneMapping` with `toneMappingExposure` set explicitly.
2. Export a pure function `renderFrame(t)`: set every animated property from t (camera path, rotations, material values), then `renderer.render(scene, camera)`. Do not use `THREE.Clock`, `getDelta()` or accumulating updates in export mode.
3. glTF animations: load with `GLTFLoader` (and `DRACOLoader` if compressed), create an `AnimationMixer`, play clips, then in `renderFrame` call `mixer.setTime(t)` so the pose depends only on t.
4. Camera moves: define keyframes and sample with easing, or a `CatmullRomCurve3` path with `getPointAt(ease(u))`; aim with `camera.lookAt(target)` each frame.
5. Lighting: an HDRI environment via `HDRLoader` (r180+; `RGBELoader` is deprecated) plus `PMREMGenerator` gives realistic reflections; add one key light for shape. Record HDRI source and licence (Poly Haven HDRIs are CC0).
6. Randomness: seeded PRNG only (particles, scatter), generated once at setup from a constant seed.
7. Wait for readiness before frame 0: all loaders resolved, textures uploaded (`renderer.compile(scene, camera)`), fonts loaded.
8. Capture with Playwright: call `renderFrame(f / fps)` for each frame and screenshot the canvas, piping PNGs to `ffmpeg -f image2pipe -framerate 30 -i - -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart out.mp4`. In Remotion use `@remotion/three` and derive t from `useCurrentFrame()`.
9. Quality: antialiasing via MSAA or a post FXAA or SMAA pass; render at 2x and downscale with ffmpeg `scale=1920:1080:flags=lanczos` for the cleanest edges.

## Checks (done when)
- Frame N rendered alone equals frame N from a full sequential capture.
- No frame is blank or black (preserveDrawingBuffer on, assets loaded).
- Colors match the design reference (sRGB output, tone mapping chosen deliberately).
- Every model, texture and HDRI has a licence entry with attribution where required (for example CC BY on Sketchfab).
- Encoded output passes ffprobe spec and plays on mobile.

## Pitfalls
- Driving animation with `clock.getDelta()`; capture speed is not real time, so motion breaks.
- Device pixel ratio above 1 changes output size; force 1 and set size explicitly.
- Shadow map acne and flicker between frames; tune `shadow.bias` and map size, or bake lighting.
- Heavy post-processing passes slow capture; render at final size and profile.
- Using a glTF sample model without checking its individual licence.
