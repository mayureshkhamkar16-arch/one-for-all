---
name: ai-media-generation
description: Generates images, video, voice and music with AI tools responsibly, with consistent references, seeds, licence checks, consent, provenance and disclosure.
category: media
triggers: [ai video, ai image, generate footage, text to video, image to video, ai voice, ai music, generative media]
agents: [creative-studio, motion-master, prompt-forge]
---
# AI media generation

Generated stills, clips, voices or music that are consistent across shots, legally usable for the intended purpose and clearly labelled where required.

## When to use
- Concept art, storyboards, B-roll or stylized shots that would be costly to shoot.
- Fast variations for ads or thumbnails.
- Synthetic voice or music where licensed or consented options exist.
- A pipeline needs repeatable generation with records of how each asset was made.

## Steps
1. Read the provider terms before generating: commercial use rights, ownership of outputs, restrictions (logos, real people, political or medical content), and whether outputs may be used for paid ads.
2. Define a reference pack: style frames, a character or product sheet (front, side, three-quarter), palette, lens and lighting notes. Reuse it in every prompt or as image references for consistency.
3. Prompt structure: subject, action, setting, camera (shot size, lens, movement), lighting, style, aspect ratio, duration. Keep a prompt template per project.
4. Fix what can be fixed: seed, model version, resolution and aspect ratio; log them with the prompt per asset (`gen_log.csv`: file, provider, model, version, seed, prompt, reference ids, date).
5. Generate in small batches, select, then upscale or extend; prefer image-to-video from an approved still over pure text-to-video for continuity.
6. Never generate real, identifiable people, voices or trademarks without written consent or rights; never imitate a living artist by name for commercial work; never fabricate news footage or documents presented as real.
7. Post-process in a normal pipeline: conform frame rate (CFR), grade to match live footage, add grain to unify, and fix hands, text and logos by compositing rather than regenerating endlessly.
8. Provenance: keep C2PA Content Credentials when the tool writes them (inspect with an open-source C2PA command-line tool); do not strip them on export where possible.
9. Disclose: set the platform AI or altered-content label where policy requires it (realistic synthetic people, events or voices), and note synthetic media in client deliverables.
10. Run a licence and rights review for every generated asset before it enters the final timeline.

## Checks (done when)
- Every generated asset has a row in the generation log and the licence ledger.
- No real person, voice or brand appears without documented consent or rights.
- Shots of the same character or product match the reference sheet on side-by-side review.
- Required platform disclosures are set on each upload.
- Final clips are CFR and match the project frame rate and color.

## Pitfalls
- Assuming outputs are owned or copyright-protected everywhere; rules differ by country and provider.
- Regenerating whole shots to fix small defects; composite fixes instead.
- On-screen text from generators is often garbled; add text in the motion tool.
- Losing the seed and prompt, making revisions impossible; log at generation time.
- Escalate to legal counsel for ads, regulated industries or likeness questions.
