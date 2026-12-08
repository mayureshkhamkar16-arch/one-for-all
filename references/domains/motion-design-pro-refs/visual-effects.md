# Visual Effects Reference

## 1. Particle Systems

### CSS-Only Floating Particles (Lightweight)

```tsx
const FloatingParticles: React.FC<{ count?: number; color?: string }> = ({
  count = 40, color = 'rgba(255,255,255,0.6)',
}) => {
  const frame = useCurrentFrame();

  const particles = Array.from({ length: count }, (_, i) => {
    const seed = i * 137.508; // golden angle spread
    const x = (Math.sin(seed) * 50 + 50);
    const baseY = (Math.cos(seed * 0.7) * 50 + 50);
    const speed = 0.3 + (i % 5) * 0.1;
    const y = ((baseY - frame * speed * 0.1) % 110) - 10; // loop
    const size = 2 + (i % 4);
    const opacity = 0.3 + Math.sin(frame * 0.05 + i) * 0.2;

    return { x, y, size, opacity };
  });

  return (
    <AbsoluteFill style={{ pointerEvents: 'none' }}>
      {particles.map((p, i) => (
        <div key={i} style={{
          position: 'absolute',
          left: `${p.x}%`,
          top: `${p.y}%`,
          width: p.size,
          height: p.size,
          borderRadius: '50%',
          background: color,
          opacity: p.opacity,
        }} />
      ))}
    </AbsoluteFill>
  );
};
```

### Burst Particles (Anime.js)

```tsx
import anime from 'animejs';

// In useEffect, triggered at specific frame
useEffect(() => {
  if (frame === BURST_FRAME) {
    anime({
      targets: '.particle',
      translateX: () => anime.random(-300, 300),
      translateY: () => anime.random(-300, 300),
      scale: [{ value: 1 }, { value: 0 }],
      opacity: [{ value: 1 }, { value: 0 }],
      duration: 800,
      delay: anime.stagger(10),
      easing: 'easeOutExpo',
    });
  }
}, [frame]);
```

### Star Field (CSS + JS)

```tsx
const StarField: React.FC<{ count?: number }> = ({ count = 80 }) => {
  const frame = useCurrentFrame();
  const stars = Array.from({ length: count }, (_, i) => ({
    x: (i * 97.3) % 100,
    y: (i * 63.7) % 100,
    size: 1 + (i % 3) * 0.5,
    twinkle: Math.sin(frame * 0.08 + i * 0.4) * 0.4 + 0.6,
  }));

  return (
    <AbsoluteFill style={{ background: 'transparent', pointerEvents: 'none' }}>
      {stars.map((s, i) => (
        <div key={i} style={{
          position: 'absolute',
          left: `${s.x}%`,
          top: `${s.y}%`,
          width: s.size,
          height: s.size,
          borderRadius: '50%',
          background: 'white',
          opacity: s.twinkle,
        }} />
      ))}
    </AbsoluteFill>
  );
};
```

---

## 2. Glow Effects

### Text Glow

```tsx
// CSS glow on text
style={{
  textShadow: `
    0 0 20px rgba(255,200,50,0.8),
    0 0 60px rgba(255,150,0,0.5),
    0 0 100px rgba(255,100,0,0.3)
  `,
}}

// Pulsing glow (frame-driven)
const glowIntensity = interpolate(
  Math.sin(frame * 0.05),
  [-1, 1], [0.5, 1.5],
);
style={{
  textShadow: `0 0 ${30 * glowIntensity}px rgba(100,200,255,${0.7 * glowIntensity})`,
}}
```

### Element Glow / Neon Border

```tsx
style={{
  boxShadow: `
    0 0 0 1px rgba(120,200,255,0.8),
    0 0 20px rgba(120,200,255,0.5),
    0 0 60px rgba(120,200,255,0.2),
    inset 0 0 30px rgba(120,200,255,0.1)
  `,
}}
```

### Aurora Background (Animated)

```tsx
const Aurora: React.FC = () => {
  const frame = useCurrentFrame();
  const hue1 = (frame * 0.3) % 360;
  const hue2 = (frame * 0.2 + 120) % 360;

  return (
    <AbsoluteFill style={{
      background: `
        radial-gradient(ellipse at 20% 50%, hsla(${hue1},80%,40%,0.4) 0%, transparent 60%),
        radial-gradient(ellipse at 80% 30%, hsla(${hue2},80%,40%,0.4) 0%, transparent 60%),
        radial-gradient(ellipse at 50% 90%, hsla(${(hue1+60)%360},80%,30%,0.3) 0%, transparent 50%),
        #050510
      `,
      pointerEvents: 'none',
    }} />
  );
};
```

---

## 3. Three.js Layer in Remotion

```tsx
import * as THREE from 'three';
import { useEffect, useRef } from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';

const ThreeBackground: React.FC = () => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();

  const sceneRef = useRef<THREE.Scene | null>(null);
  const cameraRef = useRef<THREE.PerspectiveCamera | null>(null);
  const rendererRef = useRef<THREE.WebGLRenderer | null>(null);
  const meshRef = useRef<THREE.Mesh | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(75, width / height, 0.1, 100);
    camera.position.z = 4;

    const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
    renderer.setSize(width, height);
    renderer.setPixelRatio(2);

    // Particle field
    const geo = new THREE.BufferGeometry();
    const count = 3000;
    const positions = new Float32Array(count * 3);
    for (let i = 0; i < count * 3; i++) {
      positions[i] = (Math.random() - 0.5) * 20;
    }
    geo.setAttribute('position', new THREE.BufferAttribute(positions, 3));

    const mat = new THREE.PointsMaterial({
      size: 0.04,
      color: new THREE.Color('#ffffff'),
      transparent: true,
      opacity: 0.6,
    });

    const points = new THREE.Points(geo, mat);
    scene.add(points);

    sceneRef.current = scene;
    cameraRef.current = camera;
    rendererRef.current = renderer;
    meshRef.current = points as unknown as THREE.Mesh;

    return () => {
      renderer.dispose();
      geo.dispose();
      mat.dispose();
    };
  }, []);

  useEffect(() => {
    const scene = sceneRef.current;
    const camera = cameraRef.current;
    const renderer = rendererRef.current;
    const points = meshRef.current;
    if (!scene || !camera || !renderer || !points) return;

    const t = frame / fps;
    points.rotation.y = t * 0.1;
    points.rotation.x = t * 0.05;
    camera.position.z = 4 - t * 0.05;

    renderer.render(scene, camera);
  }, [frame, fps]);

  return (
    <AbsoluteFill>
      <canvas
        ref={canvasRef}
        style={{ width: '100%', height: '100%', position: 'absolute' }}
        width={width}
        height={height}
      />
    </AbsoluteFill>
  );
};
```

### Three.js Mesh Gradient Background

```tsx
// Icosahedron wireframe + slow rotation = premium abstract bg
const geo = new THREE.IcosahedronGeometry(2.5, 3);
const mat = new THREE.MeshBasicMaterial({
  color: new THREE.Color('#1a1a4e'),
  wireframe: true,
  transparent: true,
  opacity: 0.3,
});
const mesh = new THREE.Mesh(geo, mat);
scene.add(mesh);

// In frame update:
mesh.rotation.x = t * 0.15;
mesh.rotation.y = t * 0.2;
```

---

## 4. CSS Blend Mode Effects

```tsx
// Duotone
style={{
  filter: 'grayscale(100%)',
  // Then overlay with mix-blend-mode colors
}}

// Glitch / RGB shift
style={{
  filter: `
    drop-shadow(${glitch}px 0 0 rgba(255,0,0,0.8))
    drop-shadow(-${glitch}px 0 0 rgba(0,255,255,0.8))
  `,
}}

// VHS scan lines
const ScanLines: React.FC = () => (
  <AbsoluteFill style={{
    backgroundImage: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.08) 0px, rgba(0,0,0,0.08) 1px, transparent 1px, transparent 3px)',
    pointerEvents: 'none',
    zIndex: 100,
  }} />
);
```

---

## 5. Glassmorphism Card

```tsx
const GlassCard: React.FC<{ children: React.ReactNode; frame: number; enterAt: number }> = ({
  children, frame, enterAt,
}) => {
  const progress = spring({
    frame: frame - enterAt,
    fps: 30,
    config: { damping: 14, stiffness: 160 },
  });

  return (
    <div style={{
      background: 'rgba(255,255,255,0.08)',
      backdropFilter: 'blur(20px)',
      WebkitBackdropFilter: 'blur(20px)',
      border: '1px solid rgba(255,255,255,0.15)',
      borderRadius: 24,
      padding: '40px 48px',
      transform: `translateY(${(1 - progress) * 60}px) scale(${0.92 + progress * 0.08})`,
      opacity: progress,
    }}>
      {children}
    </div>
  );
};
```

---

## 6. Cinematic Letter Box (Film Format)

```tsx
const Letterbox: React.FC<{ ratio?: number }> = ({ ratio = 0.1 }) => {
  const { height } = useVideoConfig();
  const barH = height * ratio;
  return (
    <>
      <div style={{ position:'absolute', top:0, left:0, right:0, height:barH, background:'#000', zIndex:500 }} />
      <div style={{ position:'absolute', bottom:0, left:0, right:0, height:barH, background:'#000', zIndex:500 }} />
    </>
  );
};
```

---

## 7. Scene Transition Effects

### Flash Cut

```tsx
const FlashCut: React.FC<{ triggerFrame: number; duration?: number }> = ({
  triggerFrame, duration = 6,
}) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(
    frame,
    [triggerFrame, triggerFrame + duration / 2, triggerFrame + duration],
    [0, 1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );
  return (
    <AbsoluteFill style={{ background: 'white', opacity, pointerEvents: 'none', zIndex: 999 }} />
  );
};
```

### Horizontal Wipe

```tsx
const HorizontalWipe: React.FC<{ triggerFrame: number; duration?: number; color?: string }> = ({
  triggerFrame, duration = 20, color = '#000000',
}) => {
  const frame = useCurrentFrame();
  const x = interpolate(
    frame,
    [triggerFrame, triggerFrame + duration / 2, triggerFrame + duration],
    [-100, 0, 100],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic) }
  );
  return (
    <AbsoluteFill style={{
      background: color,
      transform: `translateX(${x}%)`,
      pointerEvents: 'none',
      zIndex: 990,
    }} />
  );
};
```
