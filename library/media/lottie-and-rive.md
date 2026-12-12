---
name: lottie-and-rive
description: Chooses, exports and integrates Lottie and Rive animations for web, apps and video, with frame-exact playback, size budgets and licence checks.
category: media
triggers: [lottie, rive, bodymovin, dotlottie, vector animation, animated icon, state machine animation, json animation]
agents: [motion-master, lenisap-bits, mobile-master]
---
# Lottie and Rive

Lightweight vector animation shipped to web and apps, and rendered frame-exact into video when needed.

## When to use
- Animated icons, empty states, onboarding and loaders in web or mobile apps.
- Reusing After Effects motion in product UI.
- Interactive animations driven by state (hover, toggle, progress) where Rive fits.
- Dropping vector animation into a Remotion or canvas video.

## Steps
1. Choose: Lottie for After Effects-authored, mostly linear playback and wide tool support; Rive for interactive state machines, runtime inputs and smaller files authored in the Rive editor.
2. Lottie export: from After Effects with the Bodymovin plugin or LottieFiles export. Stick to supported features (shapes, masks, trim paths, transforms); avoid effects, expressions-heavy rigs and 3D layers. Convert text to shapes or embed font glyphs. Prefer `.lottie` (dotLottie, zipped) for size.
3. Web playback with lottie-web: `lottie.loadAnimation({ container, renderer: 'svg', loop: false, autoplay: false, path: '/anim.json' })`; for frame-exact control call `anim.goToAndStop(frame, true)`. dotLottie: `@lottiefiles/dotlottie-web` with `new DotLottie({ canvas, src })` and `setFrame(n)`.
4. In Remotion use `@remotion/lottie` (`<Lottie animationData={data} />`), which syncs the animation to `useCurrentFrame()`.
5. Rive web: `@rive-app/canvas` with `new Rive({ src: '/file.riv', canvas, stateMachines: 'Main', autoplay: true, onLoad: () => r.resizeDrawingSurfaceToCanvas() })`; drive inputs from `r.stateMachineInputs('Main')` by setting `value` or calling `fire()`.
6. Budgets: target under 100 KB for icons and under 500 KB for hero animations; check layer count and image assets embedded as base64.
7. Accessibility: honor `prefers-reduced-motion` (show the final frame or a static image), do not loop decorative animation indefinitely near text, and give meaningful animations a text alternative.
8. For video export, render via the frame-exact API (Remotion or seeked playback captured by Playwright), never by screen-recording real-time playback.
9. Licence: animations from marketplaces carry their own licence (free, attribution or paid); log source and terms. Embedded fonts need licences that allow embedding.

## Checks (done when)
- Animation renders identically in Chrome, Safari and the target mobile runtime.
- File size is within budget and no raster images are embedded unintentionally.
- Reduced-motion users get a static or minimal version.
- Seeking to any frame shows the correct pose (frame-exact test).
- Every animation file has a source and licence entry.

## Pitfalls
- After Effects effects and blend modes that the player does not support silently disappear; test in the target player early.
- SVG renderer with hundreds of layers is slow on mobile; use canvas renderer or simplify.
- Text layers fall back to system fonts; convert to outlines.
- Rive state machine names and input names are case sensitive; keep a contract list shared with developers.
