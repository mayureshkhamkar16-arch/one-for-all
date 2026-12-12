---
name: ui-demo-recording
description: Records polished, repeatable product demo videos of a web UI with scripted browser automation, clean data and simple post-processing.
category: frontend
triggers: [demo video, record ui, screen recording, product demo, playwright video, release video, feature walkthrough]
agents: [motion-master, creative-studio, test-swarm]
---
# Scripted UI Demo Recording

You get a demo video generated from a script, so it can be re-recorded after every UI change with the same pacing, data and framing.

## When to use
- Release notes, changelogs or landing pages need short feature clips.
- Demos must be re-shot often because the UI keeps changing.
- Manual screen recordings show typos, stray cursors and personal data.
- Sales or support needs consistent walkthrough videos.

## Steps
1. Write a shot list: each step, what is on screen, and target duration. Keep clips 10 to 45 seconds per feature.
2. Seed a demo environment with realistic but fictional data: fake names, sample products, placeholder emails like `user@example.com`. Never record production customer data or real secrets.
3. Script the flow with Playwright and turn on video recording for the browser context:
   ```ts
   const browser = await chromium.launch({ slowMo: 80 });
   const context = await browser.newContext({
     viewport: { width: 1280, height: 720 },
     recordVideo: { dir: "videos/", size: { width: 1280, height: 720 } },
     colorScheme: "light",
   });
   const page = await context.newPage();
   await page.goto(process.env.DEMO_URL!);
   await page.getByRole("button", { name: "New project" }).click();
   await page.getByLabel("Name").pressSequentially("Launch plan", { delay: 60 });
   await context.close(); // video file is finalized on close
   ```
4. Pace for viewers: type with a per-key delay, pause with `page.waitForTimeout` between steps for reading time, and wait on real UI states (`expect(...).toBeVisible()`) before moving on.
5. Hide noise: dismiss cookie banners and onboarding tours via seeded state, set a fixed locale and timezone in the context, and freeze clocks if timestamps show.
6. Show the pointer if needed by injecting a small cursor overlay script, since headless recordings do not draw the system cursor.
7. Post-process with ffmpeg: trim, convert WebM to MP4 (H.264) for compatibility, and make a short GIF or WebP loop if required.
8. Add captions or a voiceover script; burn in key captions because many viewers watch muted.
9. Store the script in the repo and run it in CI on release branches to refresh videos.

## Checks (done when)
- Running the script twice produces equivalent videos with no manual steps.
- No real personal data, tokens or internal URLs appear in any frame.
- Video is 1280 by 720 or larger, MP4 H.264, and under the target duration.
- Each step waits on UI state, not fixed sleeps only, so it does not break on slower machines.
- Captions or text overlays explain each step without sound.

## Pitfalls
- Recording against a live production account leaks customer data; always use a seeded demo tenant.
- Fixed waits only make scripts flaky; combine state waits with short pauses for pacing.
- Default fast automation looks robotic and is too quick to follow; slow it down.
- Leaving dev tools banners, debug toolbars or staging labels visible.
- Forgetting to close the context, which leaves the video file incomplete.
