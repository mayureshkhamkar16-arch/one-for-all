# GSAP Motion Patterns for Remotion

> GSAP 3.13+ is 100% free including all bonus plugins (SplitText, ScrollTrigger, etc.)
> In Remotion: use GSAP inside `useEffect` synced to frame via `gsap.globalTimeline.seek()`

## Setup in Remotion

```tsx
import { useEffect, useRef } from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import gsap from 'gsap';
import { SplitText } from 'gsap/SplitText';

gsap.registerPlugin(SplitText);

const MyGSAPScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const containerRef = useRef<HTMLDivElement>(null);
  const tlRef = useRef<gsap.core.Timeline | null>(null);

  useEffect(() => {
    if (!containerRef.current) return;

    // Build timeline ONCE
    const tl = gsap.timeline({ paused: true });
    tlRef.current = tl;

    const split = new SplitText('.hero-text', { type: 'chars,words' });

    tl.from(split.chars, {
      y: 80,
      opacity: 0,
      stagger: 0.04,
      duration: 0.6,
      ease: 'power3.out',
    });

    return () => {
      tl.kill();
      split.revert();
    };
  }, []);

  // Seek timeline to current frame
  useEffect(() => {
    if (!tlRef.current) return;
    tlRef.current.seek(frame / fps);
  }, [frame, fps]);

  return (
    <div ref={containerRef}>
      <h1 className="hero-text" style={{ fontSize: 120, fontWeight: 900 }}>
        YOUR BRAND
      </h1>
    </div>
  );
};
```

## SplitText Patterns

```tsx
// Character stagger reveal (most common)
tl.from(split.chars, {
  y: 100,
  opacity: 0,
  rotateX: -90,
  transformOrigin: '50% 50% -30px',
  stagger: { amount: 0.6, from: 'start' },
  ease: 'back.out(1.7)',
  duration: 0.8,
});

// Word-by-word from center
tl.from(split.words, {
  scale: 0.5,
  opacity: 0,
  stagger: { amount: 0.5, from: 'center' },
  ease: 'power4.out',
});

// Line wipe reveal
tl.from(split.lines, {
  xPercent: -100,
  opacity: 0,
  stagger: 0.15,
  duration: 0.7,
  ease: 'power2.inOut',
});

// Scramble text (glitch reveal)
// Requires ScrambleText plugin
tl.to('.text', {
  duration: 1.5,
  scrambleText: { text: 'FINAL TEXT', chars: '!@#$%^&*', speed: 0.5 },
  ease: 'none',
});
```

## Kinetic Typography Timeline

```tsx
// Full 10-second kinetic text sequence
const buildKineticTimeline = (tl: gsap.core.Timeline) => {
  const split1 = new SplitText('#line1', { type: 'chars' });
  const split2 = new SplitText('#line2', { type: 'words' });
  const split3 = new SplitText('#line3', { type: 'chars' });

  // 0s: Line 1 enters
  tl.from(split1.chars, {
    y: 80, opacity: 0,
    stagger: 0.03, duration: 0.5, ease: 'power3.out',
  }, 0);

  // 2s: Line 1 exits, Line 2 enters
  tl.to(split1.chars, {
    y: -80, opacity: 0,
    stagger: 0.02, duration: 0.4, ease: 'power2.in',
  }, 2);

  tl.from(split2.words, {
    scale: 1.4, opacity: 0,
    stagger: 0.1, duration: 0.6, ease: 'expo.out',
  }, 2.2);

  // 5s: Emphasis pulse on Line 2
  tl.to('#line2', {
    scale: 1.05, duration: 0.1, ease: 'none',
    yoyo: true, repeat: 1,
  }, 5);

  // 7s: All out, Line 3 in (finale)
  tl.to('#line2', { opacity: 0, y: -40, duration: 0.5, ease: 'power2.in' }, 7);

  tl.from(split3.chars, {
    y: 120, opacity: 0, rotationX: -90,
    stagger: { amount: 0.8, from: 'center' },
    duration: 0.8, ease: 'back.out(2)',
  }, 7.5);
};
```

## Particle Timeline (Pure GSAP)

```tsx
// Create DOM particles, animate with GSAP
const buildParticleTimeline = (container: HTMLElement, count: number, tl: gsap.core.Timeline) => {
  const particles = Array.from({ length: count }, (_, i) => {
    const el = document.createElement('div');
    el.style.cssText = `
      position:absolute; width:4px; height:4px;
      border-radius:50%; background:rgba(255,255,255,0.8);
      left:${Math.random() * 100}%; top:${Math.random() * 100}%;
    `;
    container.appendChild(el);
    return el;
  });

  // Float animation
  tl.from(particles, {
    y: () => gsap.utils.random(20, 80),
    x: () => gsap.utils.random(-30, 30),
    opacity: 0,
    scale: () => gsap.utils.random(0.5, 2),
    duration: () => gsap.utils.random(1, 2),
    stagger: { amount: 2, from: 'random' },
    ease: 'power1.out',
  }, 0);

  // Burst on cue (e.g. at 3s)
  tl.to(particles, {
    x: () => gsap.utils.random(-200, 200),
    y: () => gsap.utils.random(-200, 200),
    opacity: 0,
    scale: 0,
    duration: 0.8,
    stagger: { amount: 0.4, from: 'random' },
    ease: 'power3.in',
  }, 3);
};
```

## Logo Sting (3-second)

```tsx
// SVG path draw + scale entrance
tl
  .set('#logo-path', { strokeDasharray: '1000', strokeDashoffset: '1000' })
  .to('#logo-path', {
    strokeDashoffset: 0,
    duration: 1.2,
    ease: 'power2.inOut',
  }, 0)
  .from('#logo-fill', {
    opacity: 0,
    duration: 0.4,
  }, 0.8)
  .from('#logo-tagline', {
    y: 20,
    opacity: 0,
    duration: 0.5,
    ease: 'power2.out',
  }, 1.2);
```

## Morphing Shapes (SVG)

```tsx
import { MorphSVGPlugin } from 'gsap/MorphSVGPlugin';
gsap.registerPlugin(MorphSVGPlugin);

tl.to('#shape1', {
  morphSVG: '#shape2',
  duration: 1.5,
  ease: 'power2.inOut',
}, 2);
```

## Counter Animations

```tsx
// Stat counter with flip-board feel
const obj = { val: 0 };
tl.to(obj, {
  val: 98.7,
  duration: 2,
  ease: 'power2.out',
  onUpdate: () => {
    const el = document.querySelector('.stat-value');
    if (el) el.textContent = obj.val.toFixed(1) + '%';
  },
}, 1);
```

## DrawSVG (Line animations)

```tsx
import { DrawSVGPlugin } from 'gsap/DrawSVGPlugin';
gsap.registerPlugin(DrawSVGPlugin);

// Line draws in
tl.from('.line', { drawSVG: '0%', duration: 1.5, ease: 'power2.inOut' }, 0);
tl.from('.circle-outline', { drawSVG: '0% 0%', duration: 1, ease: 'power3.out' }, 0.5);
```

## Magnetic Hover (for interactive preview: not video)

```tsx
// Magnetic pull effect - for web previews
const magneticHover = (el: HTMLElement) => {
  el.addEventListener('mousemove', (e) => {
    const rect = el.getBoundingClientRect();
    const cx = rect.left + rect.width / 2;
    const cy = rect.top + rect.height / 2;
    const dx = (e.clientX - cx) * 0.25;
    const dy = (e.clientY - cy) * 0.25;
    gsap.to(el, { x: dx, y: dy, duration: 0.3, ease: 'power2.out' });
  });
  el.addEventListener('mouseleave', () => {
    gsap.to(el, { x: 0, y: 0, duration: 0.5, ease: 'elastic.out(1, 0.5)' });
  });
};
```

## Ease Reference (Best Ones)

```
power2.out - Standard smooth deceleration
power3.out - Faster exit from starting position  
power4.out - Very fast initial movement
expo.out - Dramatic fast-to-slow (great for text reveals)
back.out(1.7) - Slight overshoot, premium feel
elastic.out(1,0.5) - Springy, GenZ style
circ.out - Circular easing, smooth
none - Linear (use sparingly, e.g. counters)
```
