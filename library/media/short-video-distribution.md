---
name: short-video-distribution
description: Packages and publishes vertical short videos to TikTok, Reels and Shorts with correct specs, hooks, captions, covers and per-platform metadata.
category: media
triggers: [shorts, reels, tiktok upload, vertical video, post short video, cross post, short form distribution, 9:16 export]
agents: [motion-master, growth-master]
---
# Short video distribution

One master vertical edit adapted and posted natively to each short-form platform, with specs and metadata that give it a fair chance.

## When to use
- Publishing the same short to several platforms.
- Repurposing long videos or podcasts into clips.
- Views are low and you suspect packaging rather than content.
- Setting up a weekly short-form posting routine.

## Steps
1. Master spec: 1080 by 1920, 30 fps CFR, H.264 high profile, `yuv420p`, `+faststart`, AAC 48 kHz 192 kbps, -14 LUFS integrated, true peak -1 dBTP. Keep a clean master without burned watermarks.
2. Hook in the first 1 to 2 s: show the payoff or the question visually, text hook on screen in frame 1, no logo intro.
3. Safe zones: keep text and faces out of the top 250 px, bottom 400 px and right 160 px; check with a current overlay template per platform because UI changes.
4. Burn in captions (most views start muted), 1 to 4 words at a time, high contrast.
5. Length: check each platform's current maximum and recommended length before exporting; tighter cuts usually retain better. Loop-friendly endings (last frame flows into first) help rewatches.
6. Cover frame: pick or design a frame with readable title text inside the center square crop, since profile grids crop covers.
7. Per platform: upload natively (no other app's watermark), write a caption with the hook restated and a clear call to action, 3 to 5 relevant hashtags, add alt text where offered, and set the AI-generated content label if any synthetic media is present.
8. Music: use only licensed tracks or platform library audio within its terms; platform library audio often is not cleared for ads.
9. Schedule consistently and log every post: platform, URL, date, length, hook text.
10. After 48 hours and 7 days, record views, average watch time, completion rate, shares, saves and follows; change one variable (hook, length, cover) per experiment.

## Checks (done when)
- ffprobe confirms the master spec; file under each platform's size limit.
- Overlay check shows no text or faces under platform UI.
- Captions are present and correct on every version.
- Each post has caption, hashtags, cover and any required AI or paid-partnership disclosure.
- A metrics row exists per post for review.

## Pitfalls
- Reposting a file with another platform's watermark; export clean from the master.
- Exporting at 60 fps or 4K for shorts adds size without benefit; re-encoding on upload can soften it.
- Hook that only works with sound; viewers scroll muted.
- Copying trending audio into ads without a licence.
- Judging a post in the first hour; wait for at least 48 hours of data.
