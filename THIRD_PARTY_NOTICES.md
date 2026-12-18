# Third-party notices

one-for-all includes material adapted from the MIT-licensed projects below. Each section lists the source, its license, the copyright line as it appears in the source, and the files in this repository derived from it. The full license text follows each section, copied from the source.

## mattpocock/skills

- Source: https://github.com/mattpocock/skills
- License: MIT (LICENSE file in the repository)
- Copyright line: see the license text below
- Derived files:
  - agents/grill-me.md (skills/productivity/grill-me/SKILL.md, skills/productivity/grilling/SKILL.md; the modes, codebase-first answers and decision log were added here in 3.7)
  - agents/tdd-loop.md (skills/engineering/tdd/SKILL.md, tests.md, mocking.md)
  - agents/debug-loop.md (skills/engineering/diagnosing-bugs/SKILL.md)
  - agents/spec-runner.md (skills/engineering/implement-spec/SKILL.md, skills/engineering/implement/SKILL.md)
  - agents/two-pass-review.md (skills/engineering/code-review/SKILL.md)
  - agents/spec-synth.md (skills/engineering/to-spec/SKILL.md)
  - agents/ticket-slicer.md (skills/engineering/to-tickets/SKILL.md)
  - agents/deep-modules.md (skills/engineering/codebase-design/SKILL.md, DEEPENING.md, DESIGN-IT-TWICE.md)
  - commands/ofa-grill.md, commands/ofa-tdd.md, commands/ofa-debug.md, commands/ofa-spec.md, commands/ofa-review.md

```
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## addyosmani/agent-skills

- Source: https://github.com/addyosmani/agent-skills
- License: MIT (LICENSE file in the repository)
- Copyright line: see the license text below
- Derived files:
  - agents/spec-writer.md (skills/spec-driven-development/SKILL.md)
  - agents/slice-builder.md (skills/incremental-implementation/SKILL.md)
  - agents/doubt-reviewer.md (skills/doubt-driven-development/SKILL.md)
  - agents/source-verifier.md (skills/source-driven-development/SKILL.md)
  - agents/context-curator.md (skills/context-engineering/SKILL.md)
  - agents/git-workflow.md (skills/git-workflow-and-versioning/SKILL.md)
  - agents/ci-pipeline.md (skills/ci-cd-and-automation/SKILL.md)
  - agents/api-contract.md (skills/api-and-interface-design/SKILL.md)
  - agents/deprecation-planner.md (skills/deprecation-and-migration/SKILL.md)
  - agents/devtools-check.md (skills/browser-testing-with-devtools/SKILL.md)
  - references/63-checklists.md (references/definition-of-done.md, testing-patterns.md, security-checklist.md, performance-checklist.md, accessibility-checklist.md, observability-checklist.md, orchestration-patterns.md)
  - commands/ofa-doubt.md

```
MIT License

Copyright (c) 2025 Addy Osmani

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## multica-ai/andrej-karpathy-skills

- Source: https://github.com/multica-ai/andrej-karpathy-skills
- License: MIT, as declared in the repository's README.md ("## License" section) and in .claude-plugin/plugin.json ("license": "MIT"). The repository ships no LICENSE file and states no copyright year or holder line.
- Copyright line: none in the source. The plugin author named in .claude-plugin/plugin.json is "forrestchang"; it is used below as the holder.
- Derived files:
  - references/64-karpathy-principles.md (CLAUDE.md)

```
MIT License

Copyright (c) forrestchang

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Companion skills (downloaded at install, not bundled)

`scripts/companions.py` fetches these at pinned commits into `~/.claude/skills/` and copies each project's own LICENSE file next to it:

| Skill | Source | License |
|---|---|---|
| ponytail | github.com/DietrichGebert/ponytail | MIT |
| caveman | github.com/juliusbrussee/caveman | MIT or Apache-2.0 |
| i-have-adhd | github.com/ayghri/i-have-adhd | MIT |

Binary companion (downloaded at install, never bundled; checked against a pinned SHA-256 before it is written):

| Tool | Source | License | Pinned version | Status |
|---|---|---|---|---|
| rtk (token compressor, OSS edition) | https://github.com/rtk-ai/rtk (release assets `rtk-oss-*`) | Apache-2.0 | v1.4.0 (digests in `scripts/companions.py`, from the release `checksums.txt`) | downloaded at install; hook only with consent (`--rtk-hook`); `rtk-proxy` (BUSL-1.1) is never installed |


## Private Python (downloaded only when the machine has none, not bundled)

`scripts/get_python.sh` and `install.ps1` fetch CPython from github.com/astral-sh/python-build-standalone (PSF license; the licenses of its parts come with it) into `~/.ofa-python`.

## Ideas credited

These projects shaped ideas that one-for-all rewrote in its own words. They are named here as credit.

| Source (license) | Idea |
|---|---|
| pbakaus/impeccable (Apache-2.0) | deterministic design detector; heuristic scoring 0 to 4 per Nielsen heuristic plus a cognitive-load count |
| Leonxlnx/taste-skill (MIT) | render at several widths and block "done" until checks pass, max 3 fix rounds |
| anthropics/skills frontend-design | a named list of AI tells checked before building |
| emilkowalski/skills (MIT) | exact motion numbers |
| vercel-labs/web-interface-guidelines | the interaction floor |
| nextlevelbuilder/ui-ux-pro-max-skill (MIT), Dammyjay93/interface-design | one persisted design system file reloaded every session |
| VoltAgent/awesome-design-md, rohitg00/awesome-claude-design | DESIGN.md as the project's brand source of truth |
| heydamir/unslop | audit first, then direction, then ordered passes |
| eid0lon/zero-slop (Apache-2.0) | design and UX contract before code, reality pass, invented-proof flags |
| cskwork/superdesign-skill (MIT) | independent critic, dated trend check, rendered-page gate |
| ConardLi/web-design-skill (MIT) | brief read as dials (variance, motion, density), early v0 before full build |
| Vanszs/Anti-AI-UI (MIT) | severity gate, written overrides, variety rules, logo-swap test |
| samber/cc-skills frontend-design-deslop (MIT) | essence first, structure test, token limits, designed dark mode |
| obra/superpowers (MIT, Copyright (c) 2025 Jesse Vincent), https://github.com/obra/superpowers | isolated worktree with an ignore check and a baseline run, spec-compliance then code-quality review per task, plans with exact paths and one verification command per task, finish-a-branch options; adapted in references/67, agents/git-workflow.md, spec-runner.md, plan-generator.md, commands/ofa-finish.md (rewritten, no text copied) |
| adewale/audit-skill (MIT, Copyright (c) 2026 Ade Oshineye), https://github.com/adewale/audit-skill | branch audit with a Clean, Minor or Blocking verdict and a findings table, plus deep-dive areas run by sub-agents; adapted in agents/audit.md, commands/ofa-audit.md, scripts/audit_branch.py (rewritten, no text copied) |

Also credited for ideas: impeccable, taste-skill, frontend-design, emilkowalski/skills, vercel-labs/web-interface-guidelines, ui-ux-pro-max, caveman, ponytail, headroom, claude-mem, superpowers, trailofbits skills, Claude-BugHunter, obsidian-skills, last30days-skill, rtk, rea, agent-reach, system-design-primer, the-book-of-secret-knowledge, public-apis, awesome-design-md.

## Logo

The wordmark in `assets/` is drawn from Bricolage Grotesque (Copyright 2022 The Bricolage Grotesque Project Authors), licensed under the SIL Open Font License 1.1 (https://github.com/ateliertriay/bricolage). The outlines are part of the artwork; the font itself is not shipped.
