---
name: "motion-design-pro"
description: "Elite motion graphics production skill - prompt-to-MP4 pipeline using Remotion (React), GSAP, Three.js, Motion Canvas, Anime.js, and FFmpeg. Zero paid tools required. Use this skill whenever the user mentions: motion graphics, motion design, animation video, kinetic typography, reel, Instagram reel, YouTube short, brand video, logo animation, stat animation, particle effects, visual effects, cinematic text, animated infographic, Remotion, Motion Canvas, GSAP animation, video render, mp4 export, screen recording reference, reference video, reference image for animation. Covers the full Higgsfield Vibe Motion-style workflow purely in code - no Higgsfield, no HigsFields, no paid AI video tools needed. Trigger even if the user just says \"make a reel\" or \"I need motion graphics\" or pastes a reference image/video and asks to replicate it.\n"
---

#  Motion Design Pro: Prompt → MP4 Pipeline

> **Goal**: User gives a prompt (+ optional reference image/video) → You produce a production-ready Remotion component → MP4 renders as Instagram Reel (9:16) or horizontal (16:9)

---

##  Quick Decision Tree

```
User Input?
├── Text prompt only          → Generate Remotion component from scratch
├── Text + reference image    → Analyze image style → Replicate in code
├── Text + screen recording   → Extract motion patterns → Recreate as Remotion
└── Text + both               → Full reference analysis → Premium output
```

---

##  Stack (100% Free, Zero Paid Tools)

| Layer | Tool | Purpose |
|-------|------|---------|
| **Framework** | Remotion 4.x (React + TS) | Frame-based video rendering |
| **2D Animation** | GSAP 3.13+ (fully free) | Timelines, springs, kinetic text |
| **Particles/SVG** | Anime.js v4 | Particle bursts, SVG morphing |
| **3D Layer** | Three.js r160+ | Depth illusions, mesh bg, WebGL |
| **Vector Motion** | Motion Canvas | Precise explanatory animation |
| **Audio** | ElevenLabs free / MP3 | Voiceover sync |
| **Render + Merge** | FFmpeg | MP4 export, audio merge, color grade |

**Read reference files for deep API patterns:**
- `references/remotion-patterns.md` - Core Remotion API, spring, interpolate
- `references/gsap-motion.md` - GSAP timelines, SplitText, kinetic type
- `references/visual-effects.md` - Particles, glows, 3D, shaders
- `references/scene-blueprints.md` - 10 ready-made scene templates
- `references/ffmpeg-export.md` - Render commands, color grade, formats

---

##  Style Presets (Reference-Based Matching)

When user gives reference or says a style, map it:

| Style Keyword | Visual Language | Key Techniques |
|--------------|-----------------|----------------|
| **Cinematic Dark** | Black bg, gold/white text, film grain | `backdrop-filter`, `noise SVG`, letter reveal |
| **Editorial / Apple** | White bg, SF Pro-like type, surgical spacing | `spring()` entrances, minimal palette |
| **GenZ Maximalist** | Gradient mesh, chromatic aberration, noise | CSS `hue-rotate`, blend modes, particle burst |
| **Bloomberg / Data** | Dark bg, mono font, number counters | `interpolate()` count-up, bar wipes |
| **Retro Y2K** | Grain, scan lines, VHS color shift | `brightness/contrast`, `repeating-linear-gradient` |
| **Glassmorphism** | Frosted panels, aurora bg, blur layers | `backdrop-filter: blur`, opacity animation |
| **Particle Storm** | Dark field, floating orbs, depth layers | Three.js `Points`, z-parallax |
| **Minimalist Mono** | Single color accent, geometric shapes, silence | SVG path draw, `strokeDashoffset` |

---

##  Inspiration Galleries (Study, Never Copy)

Before writing a style for a launch, explainer or reel, look at real work in the category. Note the signature move of each piece; never copy its layout, art or text.

| Gallery | What it holds | Use it for |
|---|---|---|
| prompt-motion.com | Motion videos made by AI agents, each shown with the prompt or skill behind it. Filters: Product UI, Phone, Charts, Diagrams, Kinetic type, Shapes, Particles, Characters, Photos, Music, Code. | Picking a direction per category, and seeing which prompt wording produced which result. |
| capish.in | A caption and creator studio for short-form video, with caption presets (word-by-word, glow, "3D depth" text placed behind the speaker). | Reel captions and the words-behind-subject effect. |

### Style-pick gate
1. Pick 3 to 5 entries in the matching gallery category and write one line each: palette, type, signature move.
2. Turn them into 3 or 4 directions from different families (for example paper cutout, sketch explainer, Bauhaus tiles, layered papercraft), each with one foreign element such as a mascot with eyes and ears that react to the story.
3. Render one still frame per direction on the same script line, and let the user choose or mix before building the film.

---

##  Output Formats

```
Instagram Reel / TikTok / YouTube Short  →  1080 × 1920  (9:16)   30fps
Horizontal / YouTube / Presentation      →  1920 × 1080  (16:9)   30fps
Square / Feed Post                       →  1080 × 1080  (1:1)    30fps
Standard Duration: 7-15 seconds (sweet spot for reels)
```

---

##  Production Workflow

### Step 1: Parse User Input

```
FROM USER:
  - Prompt text (required)
  - Format: reel (9:16) | horizontal (16:9) | square (1:1)
  - Style: dark/light/editorial/genz/etc (or detect from reference)
  - Duration: 7s / 10s / 15s (default: 10s)
  - Reference: image / screen recording / none

EXTRACT:
  - Scene count (usually 1-4 scenes for 10-15s)
  - Typography content (what words animate)
  - Color palette (from reference or style preset)
  - Motion language (fast/slow, bouncy/smooth)
  - Audio: voiceover needed? background beat?
```

### Step 2: Analyze Reference (if provided)

If reference image/video given:
1. **Color palette** - extract dominant 3-4 hex values
2. **Typography** - font weight, tracking, size hierarchy
3. **Motion language** - fast cut vs slow drift vs kinetic burst
4. **Composition** - text position, rule-of-thirds, safe zones
5. **Effects** - grain, glow, particles, blur, overlay
6. Map to nearest **Style Preset** above

### Step 3: Generate Remotion Component

→ Read `references/remotion-patterns.md` for exact API
→ Read `references/scene-blueprints.md` for template to start from
→ Produce a **single self-contained** `.tsx` file

### Step 4: GSAP/Effects Layer (if needed)

→ Read `references/gsap-motion.md` for kinetic type
→ Read `references/visual-effects.md` for particles/glow/3D

### Step 5: Render Instructions

→ Read `references/ffmpeg-export.md` for exact commands

---

##  Quick Component Shell (Always Start Here)

```tsx
// [STYLE]: Cinematic Dark | Duration: 10s | Format: 9:16
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring } from 'remotion';

const fps = 30;
const W = 1080, H = 1920; // Change to 1920×1080 for horizontal

export const MyScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // SCENE 1: 0-90 frames (0-3s)
  // SCENE 2: 90-180 frames (3-6s)
  // SCENE 3: 180-270 frames (6-9s)
  // OUTRO:   270-300 frames (9-10s)

  return (
    <AbsoluteFill style={{ background: '#0a0a0a', fontFamily: 'Inter, sans-serif' }}>
      {/* Layers go here: bg → effects → text → overlay */}
    </AbsoluteFill>
  );
};

export const RemotionRoot: React.FC = () => (
  <Composition
    id="MyScene"
    component={MyScene}
    durationInFrames={300}   // 10s × 30fps
    fps={30}
    width={W}
    height={H}
  />
);
```

---

##  Motion Principles (Never Violate These)

### Timing Laws
- **Entrance**: `spring({ frame, fps, config: { damping: 12, stiffness: 180 } })` - feels premium
- **Exit**: `interpolate(frame, [exitStart, exitStart+15], [1, 0], { extrapolateRight: 'clamp' })`
- **Stagger**: Each element enters 6-8 frames after previous
- **Scene cuts**: Hard cut or 8-frame cross-dissolve - NO wipes unless client asks

### Typography Rules
- **Hero text**: 120-180px, weight 700-900, letter-spacing -2 to -4px
- **Subtext**: 40-60px, weight 400, tracking normal
- **Reveal pattern**: Bottom-to-top slide + opacity (translateY: 40 → 0, opacity: 0 → 1)
- **Kinetic**: Per-character stagger with `split()` array map

### Color Rules
- **Dark theme**: BG `#080808` or `#0a0a0a`, text `#f5f5f5`, accent 1 vibrant color
- **Light theme**: BG `#fafafa`, text `#111111`, accent dark + 1 pop
- **Gradient overlays**: `linear-gradient(180deg, transparent 0%, rgba(0,0,0,0.8) 100%)`
- **Grain texture**: Always add `noise SVG` as top layer at 3-8% opacity for pro feel

### Animation Physics
- Fast in, slow out: `easeOutExpo` or `easeOutCubic`
- Never linear - linear = amateur
- Overshoot OK for emphasis: `spring` with `overshootClamping: false`
- Micro-delays between elements: 4-8 frames

---

##  Quality Checklist (Run Before Delivering)

```
[ ] Canvas/composition size matches requested format
[ ] All text within safe zone margins (min 80px from edge on 9:16)
[ ] No janky keyframes - all interpolations have extrapolate: 'clamp'
[ ] Spring configs tested mentally (no infinite oscillation)
[ ] Color contrast: white text on dark bg minimum 4.5:1 ratio
[ ] Font loaded via @remotion/google-fonts or bundled locally
[ ] No missing imports - component is self-contained
[ ] GSAP registered in useEffect with proper cleanup
[ ] Three.js renderer disposed on unmount
[ ] FFmpeg command tested for correct output resolution
[ ] Grain/film overlay layer present (unless minimalist style)
[ ] Audio sync frames align with beat drops if music present
```

---

##  Project Setup (Give User When Starting Fresh)

```bash
npx create-video@latest my-motion --template blank
cd my-motion
npm install

# Optional additions
npm install gsap                   # GSAP animations
npm install @remotion/google-fonts # Google fonts
npm install three @types/three     # Three.js 3D layer
npm install animejs                # Anime.js particles

# Render to MP4
npx remotion render src/index.ts MyScene out/video.mp4
```

---

##  Iteration Protocol

When user says "change X" or "make it more cinematic":

1. Identify which frames/layer they mean
2. Make minimal diff - don't rewrite whole component
3. Re-check quality checklist for affected section only
4. Give updated code block with `// CHANGED:` comments

---

##  Reference Files Index

| File | When to Read |
|------|-------------|
| `references/remotion-patterns.md` | Always - core API reference |
| `references/gsap-motion.md` | Kinetic text, complex timelines, SplitText |
| `references/visual-effects.md` | Particles, glows, Three.js layer, shader tricks |
| `references/scene-blueprints.md` | Starting from a template (10 scene types) |
| `references/ffmpeg-export.md` | Render, color grade, audio merge commands |
