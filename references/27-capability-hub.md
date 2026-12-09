# 27: Capability hub: find the owner, the skill, the scripts and the gate for any job

Open this file to see who owns a kind of work. one-for-all itself holds the pipeline, the gates and the router; each field lives in one field skill. Paths with a `skill:` prefix point inside that skill. Agents are in `agents/`.

## 1. Pipeline phases

| Phase | Owner | Read | Run or fill | Gate |
|---|---|---|---|---|
| 0 Load, 1 Intake, 2 Refine | orchestrator, `prompt-forge` (always) | `references/16-prompt-refinement.md`, `references/19-media-voice-video.md` | `scripts/media/transcribe.py`, `templates/project-brief.md` | AG1 |
| 3 Brain, 4 Research | orchestrator | `references/03-metacognition.md`, `references/07-research-protocol.md`, `references/20-regions-and-markets.md` | `scripts/freshness_scan.py`, `templates/trend-radar.md` | UC-03 |
| 5 Clarify, 6 Plan | orchestrator, `architecture-master`, `docs-master` | `references/17-clarify-plan-preview.md`, `references/11-project-type-blueprints.md`, `references/12-stack-notes.md` | `scripts/route.py`; docs-master templates | AG2, G15 |
| 7 Design | `design-master` | design-master ui, web-motion, web-3d, creative areas | `design-master:scripts/ui/` | AG3, G9, G16 |
| 7 Video | `motion-director` | its own SKILL.md | its own scripts | G10 |
| 8 Build: backend, data, APIs | `architecture-master` | backend-data area | `architecture-master:scripts/backend-data/` | G1, G15 |
| 8 Build: store | `ecommerce-master` | `references/domains/ecommerce.md` | its scripts | G7 |
| 8 Build: mobile, AI, hardware | bundled agents | `references/domains/mobile-apps.md`, `ai-engineering.md`, `hardware-firmware.md` | | G1 |
| 8 Build: algorithms | `dsa-master` | its SKILL.md | `dsa-master:scripts/stress.py`, `dsa-master:scripts/bench.py` | G1 |
| 9 Verify: security | `security-master` | appsec area, llm area for AI features | `security-master:scripts/appsec/`, `security-master:scripts/llm/llm_sec_probe.py` | G5, G19 |
| 9 Verify: legal | `legal-master` | india and global areas | `legal-master:scripts/india/` | G8 |
| 9 Verify: SEO | `seo-playbook` | seo area | `seo-playbook:scripts/seo/` | G6 |
| 9 Verify: devices, a11y, perf | `qa-perf-a11y-master` | `references/01c-checklist-performance-seo-a11y.md` | `scripts/viewport_audit.py`, `scripts/responsive_lint.py`, `scripts/ultrawide_lint.py` | G2, G3, G4 |
| 9 Verify: pipelines, hosting | `devops-master` | `references/domains/devops-deployment.md` | | G11 |
| 9 Verify: documents | `docs-master` | core and academic areas | `docs-master:scripts/core/check_docs.py` | G10 |
| 10 Jury, 11 Customer | seats from the agents above | `references/24-review-jury-and-customers.md` | `scripts/merge_reports.py` | G17, G18 |
| 12 Deliver, 13 Learn | orchestrator | `references/22-master-brain.md`, `references/08-learning-system.md` | `scripts/mistakes.py`, `scripts/lint_text.py`, `scripts/check_suite.py` | G12, G13 |

## 2. Scripts in this skill
| Script | Does |
|---|---|
| `scripts/route.py` | turns a request into mode, stages, waves and specialists |
| `scripts/viewport_audit.py` | Playwright audit from 230px to 5120px with a 10px sweep |
| `scripts/responsive_lint.py`, `scripts/ultrawide_lint.py` | static checks for responsive and wide-screen rules |
| `scripts/merge_reports.py` | merges agent and jury reports |
| `scripts/mistakes.py` | adds and searches the mistake ledger |
| `scripts/freshness_scan.py` | flags stale versions and dates in references |
| `scripts/lint_text.py` | text hygiene gate (no emojis, no em or en dashes) |
| `scripts/export_agents.py`, `scripts/install.py` | generate and install agents for Claude, Codex, Gemini and Copilot |
| `scripts/check_suite.py` | consistency gate for this skill |
| `scripts/media/` | audio and video transcription helpers |

Field scripts (lint, scan, audit, probe, bench) live in the field skills, for example `design-master:scripts/ui/slop_scan.py`, `design-master:scripts/ui/ios_finish_lint.py`, `security-master:scripts/llm/llm_sec_probe.py`.

## 3. Field skills (install the ones you use)
`design-master`, `architecture-master`, `security-master`, `seo-playbook`, `legal-master`, `docs-master`, `dsa-master`, `motion-director`, `prompt-forge`, `qa-perf-a11y-master`, `devops-master`, `ecommerce-master`. When one is missing, the router prints the fallback (references/13) and says it is the lighter version.

## 4. Same structure for every AI
The skill is plain Markdown plus Python scripts, so any model can read it. Per-tool install and agent formats are in `references/28-ai-compatibility.md`.
