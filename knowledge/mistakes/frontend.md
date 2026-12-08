# Curated mistakes: frontend

Seed entries from widely reported industry practice (tag REPORTED). The master brain verifies and extends them per task. Format: references/22-master-brain.md.

- title: 100vh layouts jump under mobile toolbars | why:  | avoid: Use svh or dvh with fallback | check: Test on a real phone and emulator | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Fixed pixel widths and no content max-width, so ultra-wide screens stretch or strand content | why:  | avoid: Fluid layout with capped, centered container | check: Audit at 2560, 2680, 3440, 3840 wide | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Hover-only interactions | why:  | avoid: Gate hover effects, provide tap and keyboard paths | check: Test touch emulation and keyboard only | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Hiding overflow with overflow-x hidden instead of fixing the cause | why:  | avoid: Find the overflowing element | check: scrollWidth equals innerWidth at all widths | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Images without dimensions cause layout shift | why:  | avoid: width and height or aspect-ratio | check: CLS under 0.1 on throttled mobile | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Disabling zoom or using px root font size | why:  | avoid: Allow zoom, use rem | check: Zoom to 200 percent keeps content usable | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Testing only in desktop Chrome | why:  | avoid: Matrix with WebKit, Gecko, low-end Android | check: Playwright projects plus one real device | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Heavy blur, shadows and canvas effects on low-end devices | why:  | avoid: Device tiers, cap pixel ratio, reduced motion | check: Throttled CPU run stays interactive | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
