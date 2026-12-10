---
description: Run every release gate (G1-G14), collect evidence, never claim. Blocks with a report if any gate fails.
---

Load `one-for-all`. Run VERIFY stage of the operating loop.

Steps:

1. G1 build: install + lint + typecheck + build. Collect stdout/stderr.
2. G2 responsive: `python3 scripts/viewport_audit.py` across 280, 320, 375, 768, 1024, 1440, 1920, 2560, 3440, 3840.
3. G3 perf: Lighthouse or equivalent on throttled mobile. LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1.
4. G4 a11y: axe, Lighthouse a11y, manual keyboard path.
5. G5 security: headers, authz probes, secrets scan.
6. G6 SEO: title, meta, OG, canonical, one H1, sitemap, robots, structured data, redirects, 404.
7. G7 forms and money paths: every form, email, payment, webhook end-to-end.
8. G8 legal: `references/09` checklist done, advice delivered.
9. G9 anti-slop: `references/05` passed.
10. G10 content: no lorem, no placeholder images, no TODO.
11. G11 observability: error tracking, uptime, backup, rollback path written.
12. G12 ledger: mistakes/lessons recorded.
13. G13 text: `python3 -I scripts/lint_text.py <paths>` passes.
14. G14 supply chain: every dep verified, lockfile committed, audit run.

For each gate, write a line in the receipt with the command and the exit code. Any gate failing blocks the stage; produce a fix-first list.

Target: $ARGUMENTS
