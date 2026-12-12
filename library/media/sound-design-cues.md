---
name: sound-design-cues
description: Designs and places sound effects and music cues for motion graphics, syncing whooshes, hits and risers to frames and mixing them under voice.
category: media
triggers: [sound design, sfx, whoosh, sound effects for animation, add sound to motion, audio cues, riser, impact sound]
agents: [motion-master, creative-studio]
---
# Sound design cues

Sound that makes motion feel physical and guides attention, placed to the frame and mixed so voice always wins.

## When to use
- Motion graphics, logo reveals, UI demos and transitions that feel flat when muted.
- Building a reusable SFX palette for a brand or series.
- Syncing hits to animation keyframes from code.
- No licensed library is available and you need simple synthesized cues.

## Steps
1. Spot the cut: list every visual event with frame number and type (enter, exit, impact, UI click, transition, reveal). Not every event gets sound; pick the ones that carry meaning.
2. Build a small palette (8 to 15 sounds): soft whoosh, hard whoosh, click, pop, tick, impact, sub hit, riser, reverse swell, shimmer, glitch. Keep one family per project so the world sounds consistent.
3. Timing rules: impacts start on the contact frame or 1 frame early; whooshes peak at the fastest point of the motion, so start them 4 to 10 frames before; risers end exactly on the reveal frame and cut, do not fade; UI clicks on the frame the state changes.
4. Layer for weight: transient (click), body (thump), tail (reverb or shimmer). Big reveals may add a sub hit below 60 Hz, but check on phone speakers where sub is inaudible.
5. Mix levels: voice is king. Music bed about 15 to 20 dB below VO in speech passages (ducked), SFX peaks roughly 6 to 12 dB below VO peaks. Pan subtly to match on-screen position for wide shots only.
6. Generate cues from code when needed: from frame cues `[{ frame: 96, sfx: 'impact' }]` compute `time = frame / fps` and place with ffmpeg `adelay` per stem, then `amix=normalize=0`. Simple synthesized whoosh: `ffmpeg -f lavfi -i "anoisesrc=color=pink:d=0.6:a=0.4" -af "afade=t=in:d=0.3,afade=t=out:st=0.3:d=0.3,lowpass=f=3000" whoosh.wav`.
7. Licence every library sound in the ledger; prefer CC0 or a commercial library licence that covers your platforms.
8. Master the full mix: -14 LUFS integrated for social, true peak -1 dBTP; check on laptop speakers, phone speaker and earbuds.

## Checks (done when)
- Every cue lands within 1 frame of its target event on a frame-by-frame review.
- VO remains intelligible over all cues on a phone speaker.
- No more than 3 sound layers play at the same instant outside the hero reveal.
- All SFX files are licensed or self-generated and recorded in the ledger.
- Final loudness and true peak meet target.

## Pitfalls
- A whoosh on every move becomes noise; reserve sound for meaningful motion.
- Starting whooshes on the motion start frame feels late; offset to the peak velocity.
- Heavy sub hits clip small speakers and eat headroom; high-pass at 30 Hz and check limiter gain reduction.
- Stock SFX with long reverb tails muddy fast edits; trim and fade tails.
- Music and SFX from different libraries clash in tone and loudness; audition the whole palette together before placing cues.
