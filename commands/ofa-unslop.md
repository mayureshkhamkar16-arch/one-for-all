---
description: Audit a UI for generic AI aesthetics and fix it in ten ordered passes (spacing, color, icons, copy, type, layout, details, motion).
---

Load `one-for-all`. Invoke `unslop` agent.

Steps:

1. Audit the path (file, folder, or URL). Report each slop sign with file and line.
2. If fewer than three signs, say so and propose small refinements. Stop here.
3. Otherwise propose three design directions, one sentence each. Wait for user choice (default 1).
4. Apply the ten passes in order, one commit per pass.
5. Re-run G9 and G2 after each pass.
6. Summary: signs removed, files touched.

Target: $ARGUMENTS
