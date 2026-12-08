# Remotion Core Patterns

## Essentials

```tsx
import {
  useCurrentFrame,
  useVideoConfig,
  interpolate,
  spring,
  Sequence,
  AbsoluteFill,
  Img,
  Audio,
  Video,
  Easing,
} from 'remotion';
```

## interpolate: Bread and Butter

```tsx
// Fade in over frames 0-20
const opacity = interpolate(frame, [0, 20], [0, 1], { extrapolateRight: 'clamp' });

// Slide up: translateY 40px → 0 over frames 10-30
const y = interpolate(frame, [10, 30], [40, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });

// Scale punch: 0.8 → 1.05 → 1 (use two interpolates)
const scaleIn = interpolate(frame, [0, 12], [0.8, 1.05], { extrapolateRight: 'clamp' });
const scaleSettle = interpolate(frame, [12, 20], [1.05, 1.0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
const scale = frame < 12 ? scaleIn : scaleSettle;

// With custom easing
const x = interpolate(frame, [0, 30], [100, 0], {
  extrapolateRight: 'clamp',
  easing: Easing.out(Easing.cubic),
});
```

## spring: Premium Feel

```tsx
// Standard entrance
const entrance = spring({ frame, fps, config: { damping: 12, stiffness: 180 } });

// Bouncy (for playful style)
const bouncy = spring({ frame, fps, config: { damping: 8, stiffness: 200, mass: 0.8 } });

// Very smooth / luxury
const smooth = spring({ frame, fps, config: { damping: 20, stiffness: 120 } });

// Delayed spring (offset frame)
const delayed = spring({ frame: frame - 15, fps, config: { damping: 12, stiffness: 180 } });

// Spring to scale
const scale = spring({ frame, fps, from: 0, to: 1, config: { damping: 14, stiffness: 160 } });
```

## Sequences: Scene Management

```tsx
// Scene at offset frame 90 (3s at 30fps)
<Sequence from={90} durationInFrames={90}>
  <Scene2 />
</Sequence>

// Layered sequences
<AbsoluteFill>
  <Sequence from={0} durationInFrames={150}><Bg /></Sequence>
  <Sequence from={10} durationInFrames={80}><Hero /></Sequence>
  <Sequence from={30} durationInFrames={60}><Sub /></Sequence>
  <Sequence from={0}><GrainOverlay /></Sequence>  {/* Always on */}
</AbsoluteFill>
```

## Kinetic Text: Per Character Animation

```tsx
const KineticText: React.FC<{ text: string; startFrame: number }> = ({ text, startFrame }) => {
  const frame = useCurrentFrame();
  const chars = text.split('');

  return (
    <div style={{ display: 'flex', overflow: 'hidden' }}>
      {chars.map((char, i) => {
        const charFrame = frame - startFrame - i * 4; // 4-frame stagger
        const y = interpolate(charFrame, [0, 18], [60, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
        const opacity = interpolate(charFrame, [0, 12], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
        return (
          <span key={i} style={{ display: 'inline-block', transform: `translateY(${y}px)`, opacity }}>
            {char === ' ' ? '\u00A0' : char}
          </span>
        );
      })}
    </div>
  );
};
```

## Word-by-Word Reveal

```tsx
const WordReveal: React.FC<{ words: string[]; startFrame: number; stagger?: number }> = ({
  words, startFrame, stagger = 8,
}) => {
  const frame = useCurrentFrame();
  return (
    <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.3em' }}>
      {words.map((word, i) => {
        const wf = frame - startFrame - i * stagger;
        const y = interpolate(wf, [0, 20], [30, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
        const opacity = interpolate(wf, [0, 15], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
        return (
          <div key={i} style={{ overflow: 'hidden', display: 'inline-block' }}>
            <span style={{ display: 'inline-block', transform: `translateY(${y}px)`, opacity }}>
              {word}
            </span>
          </div>
        );
      })}
    </div>
  );
};
```

## Number Counter

```tsx
const CountUp: React.FC<{ from: number; to: number; startFrame: number; endFrame: number; suffix?: string }> = ({
  from, to, startFrame, endFrame, suffix = '',
}) => {
  const frame = useCurrentFrame();
  const value = interpolate(frame, [startFrame, endFrame], [from, to], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.quad),
  });
  return <span>{Math.round(value).toLocaleString()}{suffix}</span>;
};
```

## Grain / Film Noise Overlay

```tsx
const GrainOverlay: React.FC<{ opacity?: number }> = ({ opacity = 0.04 }) => (
  <AbsoluteFill style={{ opacity, pointerEvents: 'none', zIndex: 999 }}>
    <svg width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <filter id="noise">
        <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="4" stitchTiles="stitch" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="100%" height="100%" filter="url(#noise)" />
    </svg>
  </AbsoluteFill>
);
```

## Vignette

```tsx
const Vignette: React.FC = () => (
  <AbsoluteFill style={{
    background: 'radial-gradient(ellipse at center, transparent 40%, rgba(0,0,0,0.7) 100%)',
    pointerEvents: 'none',
    zIndex: 998,
  }} />
);
```

## Progress Bar / Timeline Indicator

```tsx
const ProgressBar: React.FC<{ color?: string }> = ({ color = '#ffffff' }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const progress = frame / durationInFrames;
  return (
    <div style={{
      position: 'absolute', bottom: 0, left: 0, height: 3,
      width: `${progress * 100}%`, background: color,
      transition: 'none',
    }} />
  );
};
```

## Mask / Clip Reveal

```tsx
// Text revealed from bottom with mask
const MaskReveal: React.FC<{ children: React.ReactNode; startFrame: number }> = ({ children, startFrame }) => {
  const frame = useCurrentFrame();
  const clipH = interpolate(frame - startFrame, [0, 25], [0, 100], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  return (
    <div style={{ overflow: 'hidden', height: `${clipH}%` }}>
      {children}
    </div>
  );
};
```

## Chromatic Aberration Effect

```tsx
const ChromaticAberration: React.FC<{ intensity?: number }> = ({ intensity = 4 }) => {
  const frame = useCurrentFrame();
  // Pulse on beat or at scene change
  const pulse = interpolate(frame % 30, [0, 2, 4], [intensity, intensity * 2, intensity], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  return (
    <AbsoluteFill style={{
      mixBlendMode: 'screen',
      filter: `drop-shadow(${pulse}px 0 0 rgba(255,0,0,0.3)) drop-shadow(-${pulse}px 0 0 rgba(0,255,255,0.3))`,
      pointerEvents: 'none',
    }} />
  );
};
```

## Audio Sync Pattern

```tsx
// Beat drops at specific frames - define globally
const BEAT_FRAMES = [0, 30, 60, 90, 120]; // 30fps = every 1s

const pulseOnBeat = (frame: number): number => {
  for (const beat of BEAT_FRAMES) {
    const dist = frame - beat;
    if (dist >= 0 && dist <= 10) {
      return 1 + interpolate(dist, [0, 10], [0.08, 0], { extrapolateRight: 'clamp' });
    }
  }
  return 1;
};
```
