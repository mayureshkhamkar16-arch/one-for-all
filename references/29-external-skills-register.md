# 29: External UI/UX and JavaScript skills: what exists, what we absorbed, what to install

Found by web search in 2026-12. Star counts and licences come from the pages that were read and can be wrong or stale: check each repository before installing. Third-party skills are code and instructions that run with your agent's permissions. Read `SKILL.md` and every script first, pin a version, and install only what you need.

## 1. Register
| Skill | Publisher | What it adds | Licence as reported | Use here |
|---|---|---|---|---|
| frontend-design | Anthropic (`anthropics/skills`) | commit to a bold aesthetic direction before coding, ask what will be memorable, avoid generic AI look | reported as Apache-2.0 on one page and custom on another: verify | idea absorbed in design-master:references/ui/22-direction-and-anti-slop-gate.md; also present as a plugin skill in many Claude setups |
| UI/UX Pro Max | `nextlevelbuilder/ui-ux-pro-max-skill` | searchable database of styles, palettes, font pairs and UX rules plus a design-system generator script | MIT (reported) | optional install as an inspiration source; filter its output through the anti-slop gate |
| Impeccable | community | one skill with about 24 commands and about 27 deterministic anti-pattern rules, uses a browser to verify | check repo | optional; our counterpart is `design-master:scripts/ui/slop_scan.py` plus the jury Design seat |
| Taste Skill, Hallmark | community | adjustable taste parameters and anti-slop rules | check repo | optional, unreviewed |
| web-design-guidelines (Web Interface Guidelines) | Vercel (`vercel-labs`) | 100+ interface rules for accessibility, interaction, typography, performance and i18n; the skill fetches the latest rules before each review | check repo | use as the review checklist for the jury UX and Design seats; fetch fresh, do not copy |
| react-best-practices | Vercel (`vercel-labs/agent-skills`) | 40+ React and Next.js performance rules in 8 categories (waterfalls, bundle size, rendering) | MIT (reported) | install for React and Next.js work; complements `qa-perf-a11y-master` |
| composition-patterns, react-native skills | Vercel | scalable React composition; 16 React Native rules | check repo | optional for large React codebases and Expo apps |
| animation skills (Emil Kowalski set) and `gsap-skills:*` | community and GSAP | motion craft, easing and duration tables, jank diagnosis, official GSAP API | check each | already available in many Claude setups; our counterpart is `design-master` |
| frontend QA with Playwright | various | real-browser checks, screenshots, console errors | varies | our counterpart is `scripts/viewport_audit.py` |

Install command reported for the Vercel set: `npx skills add vercel-labs/agent-skills --skill <skill-name>`. Check that your tool supports that installer before running it.

## 2. Ideas absorbed, in our own words
1. Decide the direction and the one memorable thing before writing code (design-master:references/ui/22-direction-and-anti-slop-gate.md sections 2, 3 and 7).
2. Turn "avoid slop" into checks that run: `design-master:scripts/ui/slop_scan.py` counts concrete tells; the jury Design seat judges the rest.
3. Verify in a real browser at many widths, not by reading code: `scripts/viewport_audit.py`.
4. Fetch current guidelines at review time instead of freezing them in the skill (UC-03 freshness).
5. Keep rules short, numbered and checkable so any model can apply them.

## 3. How much slop will the output have, and how creative will it be?
No honest percentage exists until it is measured, and this skill has not been benchmarked yet. What exists today:
- Controls: a 12-point anti-slop gate with a 10 out of 12 pass line (design-master:references/ui/22-direction-and-anti-slop-gate.md), a direction pool of 15 styles, a rule that the direction must differ from the last five projects (`templates/design-log.md`), `design-master:scripts/ui/slop_scan.py` for static tells, a jury Design seat and a customer panel (references/24).
- What the controls cannot do: the scanner sees only static tells such as default gradients, uniform card grids, buzzwords, placeholders and uniform motion. It cannot see a dull concept. Creativity depends on the brief, real brand material (photos, product facts, copy) and the direction chosen. A brief that says "modern and clean" produces generic work with any tool.

### Benchmark to run before trusting a claim
1. Pick 5 real briefs from different sectors.
2. For each, make two builds: a plain one-line prompt on your usual model, and the full pipeline.
3. Run `design-master:scripts/ui/slop_scan.py` on both and record the index.
4. Have the jury Design seat (on a different vendor's model) score both blind, and have 3 people rank them without knowing which is which.
5. Record the scan index, the jury score and the human ranking in `templates/design-log.md`. Repeat after any change to design-master:references/ui/22-direction-and-anti-slop-gate.md.
Report the result as measured numbers with the sample size, never as a general claim.
