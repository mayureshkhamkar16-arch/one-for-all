---
name: screen-recording-demo
description: Records crisp, scripted software demos with fake data, correct capture settings, Playwright automation, zooms and redaction for edits or launch videos.
category: media
triggers: [screen recording, software demo, product demo video, record my screen, ui walkthrough, obs recording, tutorial recording]
agents: [motion-master, qa-perf-a11y-master]
---
# Screen recording demo

A smooth, readable recording of software in action, captured repeatably with safe demo data and ready for zooms and captions.

## When to use
- Product demos, tutorials, release notes videos and launch films with UI.
- Bug reproductions or walkthroughs for documentation.
- The same flow must be re-recorded after UI changes.
- Recordings keep showing personal data, notifications or jitter.

## Steps
1. Prepare: a seeded demo account with realistic but fake data (no real customer names, emails or keys), clean browser profile, bookmarks bar hidden, notifications and messaging apps off, do not disturb on.
2. Framing: set the browser window to the exact capture size (1920 by 1080, or 1280 by 720 at 1.5 to 2x scale for crisper zooms); zoom the page 110 to 150 percent so text reads on phones; increase cursor size.
3. Capture settings in OBS or a native recorder: 60 fps for UI motion (30 acceptable), constant frame rate, high quality (CRF or CQP around 16 to 18), record to MKV for crash safety and remux to MP4 after (`ffmpeg -i rec.mkv -c copy rec.mp4`).
4. Scripted capture for repeatability: Playwright with `browser.newContext({ viewport: { width: 1920, height: 1080 }, recordVideo: { dir: 'videos/', size: { width: 1920, height: 1080 } } })`; use `page.click`, `page.fill` and deliberate `page.waitForTimeout` pauses (300 to 800 ms) so actions are visible. Recorded video is real time; re-encode to CFR before editing.
5. Perform slowly: pause 0.5 to 1 s before and after each click, move the cursor in straight purposeful lines, never scroll fast.
6. Edit: cut waits and loading, speed up long tasks 2 to 4x with a visible indicator, add zoom-ins on the active area (scale 1.5 to 2.2 with ease-in-out over 18 to 24 frames), highlight clicks.
7. Redact: blur or replace any remaining personal data, tokens, URLs with internal hosts and account ids; check every frame of zoomed areas.
8. Narrate after the edit or add captions; keep keyboard shortcuts on screen as text when used.
9. Export per destination: 16:9 master; 9:16 versions recomposed with zooms rather than shrinking the whole screen.

## Checks (done when)
- No real personal data, secrets or internal URLs visible in any frame.
- Text is readable on a phone at full-screen playback.
- Output is CFR and plays without stutter at the target fps.
- The scripted flow re-runs end to end after a UI change without manual steps.
- UI shown matches the shipped version of the product.

## Pitfalls
- Recording on a high-DPI display then scaling causes blurry text; capture at a known scale and size.
- Variable frame rate recordings drift audio in editors; convert to CFR.
- Real data in demo accounts; seed fake data and review before recording.
- Moving the cursor constantly distracts; park it when talking.
