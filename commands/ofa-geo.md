---
description: Generative engine pass: citation-worthy claims, entity clarity, consistent brand facts, crawler policy per bot (training, search, user fetch), llms.txt graded honestly, AI visibility baseline. Gate G6d.
---

Run `seo-playbook` with `references/68-search-visibility.md` sections 4 and 6 on `$ARGUMENTS`.

1. Claims: each key claim gets a number, a source link and a date.
2. Entity: one brand name, an About page with facts, Organization markup with sameAs, the same facts on every owned profile.
3. Crawler policy: ask which purposes to allow (training, search citation, user fetch), then write robots.txt per token from the table in section 4. Never block search tokens by accident.
4. llms.txt: optional; say its grade (no confirmed effect) before adding it.
5. Baseline: fill `templates/ai-visibility-prompts.md` and record three runs per prompt per assistant.
6. Report G6d PASS, FAIL or NOT RUN with reasons.
