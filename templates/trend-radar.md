# Trend Radar: techniques and visual trends (update after research; verify before adopting)
Columns: item | type (visual/interaction/tech) | maturity (fad/rising/stable) | perf cost | support/risk | verdict (adopt/trial/hold/avoid) | source + date

Seed (verify before use; re-check support tables):
- CSS scroll-driven animations (`animation-timeline`) | tech | rising | low | check caniuse; keep IntersectionObserver fallback | trial | design-master:references/ui/11-trends-2026-and-directions.md
- View Transitions API (SPA + cross-document) | interaction | rising | low-med | progressive enhancement only | trial | MDN
- Bento grids with per-tile micro-interactions | visual | stable | low | easy to overuse | adopt (with restraint) | graphics.md
- Kinetic/variable typography, oversized type | visual | stable | low | check font loading/CLS | adopt | graphics.md
- Grain/noise textures, tactile neutrals | visual | stable | low | keep subtle | adopt | 04 N1
- Glassmorphism on dark/aurora backgrounds | visual | stable-declining if overused | med (backdrop-filter) | contrast + fallback | trial/hold | 04 N3
- WebGL/R3F hero accents, shader backgrounds | tech | stable | high | fallback + lazy-load | trial (showpiece only) | 06 §4
- Opt-in UI sound design | interaction | niche rising | low | default muted | trial | 06 §5
- AI-generated generic hero art / purple gradients | visual | saturated | n/a | reads as slop | avoid | 05 §1
- llms.txt | tech | unproven | trivial | no confirmed engine support | trial (harmless) | seo-master

(append new rows below)
