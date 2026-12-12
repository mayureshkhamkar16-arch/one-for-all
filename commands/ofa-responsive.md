---
description: Check that a page works from a 280px phone to a 2560px ultra-wide screen: static source scan plus a real-browser sweep with screenshots.
---

Check `$ARGUMENTS` (source paths, a URL, or both; default: the project's source folder).

1. `python3 scripts/responsive_lint.py <paths>`: viewport meta, zoom blocking, 100vh, media without size, safe areas.
2. `python3 scripts/ultrawide_lint.py <paths>`: content max-width, large-screen breakpoints, unbounded vw fonts.
3. With a URL: `python3 scripts/viewport_audit.py <url> --out .ofa/viewport` for overflow and screenshots across widths.
4. Fix errors first, then warnings; re-run all three until clean. Report findings with the screenshots.
