# 08: Learning System (get better every project, never repeat a mistake)

Honest mechanics: Claude does not remember across chats by itself. Learning persists only through files and memory the environment keeps. This skill therefore defines where lessons live, what format they use, and when to read/write them. Use whichever stores exist; prefer the project repo plus the owner's memory.

## 1. Where state lives (use in this priority)
1. **Project repo:** `.one-for-all/` folder committed (or git-ignored if owner prefers) with `ledger.md`, `design-log.md`, `taste-model.md`, `trend-radar.md`, `project-brief.md`. Created from templates/ on first use.
2. **Owner memory (Claude memory/projects):** durable preferences and taste lines only (stated by owner or clearly observed). Do not store secrets, credentials, personal/sensitive data, or client confidential details.
3. **This skill's folder:** `references/` and `templates/` are updated when a lesson is general across projects. If the skill folder is read-only in the current environment, write the proposed edit to `.one-for-all/skill-update-proposals.md` and tell the owner the exact lines to merge (or use the skill-creator flow to produce an updated package).
4. **Conversation fallback:** if no writable store exists, end the final message with a 3-line "Lessons to save" block the owner can paste into the ledger.

## 2. Read-at-start routine (<= 3 reads, cheap)
- `knowledge/instincts.md` -> the always-on reflexes (core + cross-domain, mined from the ledgers by `scripts/instincts.py`). Apply before domain work.
- `.one-for-all/ledger.md` -> apply relevant "never again" rules.
- `.one-for-all/design-log.md` -> last 5 projects' archetype/motion/palette; avoid repeating.
- `.one-for-all/taste-model.md` -> what the owner liked/rejected.
Skip files that don't exist. Do not read the whole skill.

## 3. Write-at-end routine (after delivery)
Append, never rewrite history; keep each entry <= 3 lines:
- **ledger.md:** `DATE | project | mistake or surprise | root cause | rule that prevents it | check to add`.
- **design-log.md:** `DATE | project | industry | direction | layout archetype | type pair | palette (neutral+accent) | motion level + signature moment | what the owner reacted to`.
- **taste-model.md:** concrete likes/dislikes with evidence and date, newest first; mark superseded lines.
- **trend-radar.md:** new technique/trend, source, maturity, perf cost, verdict (adopt/trial/hold/avoid).
- **project-brief.md:** the PNS brief + research digest + decisions (ADR one-liners) for that project.

## 4. Promotion rules (local lesson -> skill upgrade)
- A mistake repeated twice, or a lesson clearly general (framework quirk, new standard, new legal rule) -> propose an edit to the relevant reference file (1-5 lines) and add it to `references/03-metacognition.md` section K if it's a thinking error.
- A new reusable pattern (component recipe, motion recipe, SEO template) used successfully twice -> add to the right reference with a minimal code snippet.
- A new standard/threshold/law/version verified by search -> update the file and its "verified on" note.
- Keep SKILL.md under ~300 lines; push detail into references; keep the routing table accurate.

## 5. Taste learning loop (the "learn what I like" part)
After each deliverable, look for signals: accepted as-is (strong like), small tweaks (mostly like; note the tweak), rejected/redo (dislike; note what element), unprompted praise, copied-from references, repeated requests ("more like this"). Convert to principles, e.g.: "likes oversized serif headlines with tight tracking; dislikes carousels; prefers stagger reveals under 0.9s; wants magnetic hover on primary CTA only". Update taste-model.md. Use it as a prior, not a rule: still run research for each project and keep surprising him within his taste boundaries.

## 6. Novelty engine
Each project must add at least one new thing: a new interaction idea, layout archetype, effect, or technique (log it). Once per few projects, run a "stretch" experiment on a sandbox page (new CSS feature, shader, scroll pattern) and record results in the trend radar. Never ship an experiment into a transactional flow without the performance and accessibility gates.

## 7. Skill health checks (quarterly or when asked: "refresh one-for-all")
1. Verify time-sensitive facts (CWV thresholds, OWASP edition, WCAG version, DPDP/CERT-In dates, framework majors, browser support of CSS features) with live search; update.
2. Prune outdated items; merge duplicates; keep one-line format in checklists.
3. Re-run a sample project through the gates; note friction; fix the skill.
4. Check registry for new skills/connectors (references/10) and update routing.
5. Review ledger: convert repeated entries into permanent rules.

## 8. Privacy of the learning store
No secrets, tokens, passwords, personal data, customer lists, or confidential contract terms in any learning file. Client names only if the owner is fine with it; otherwise use codenames. Do not infer sensitive traits about people.
