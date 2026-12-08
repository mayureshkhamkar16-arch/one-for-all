# one-for-all

**One skill. The job of ten. Any AI, any stack, any country.**

[![version](https://img.shields.io/badge/version-2.9.0-black)](CHANGELOG.md)
[![license](https://img.shields.io/badge/license-MIT-black)](LICENSE)
[![install](https://img.shields.io/badge/install-stdlib_only-black)](INSTALL.md)
[![size](https://img.shields.io/badge/size-419_KB-black)](#footprint)
[![any-ai](https://img.shields.io/badge/runs_on-Claude_%7C_Codex_%7C_Gemini_%7C_Cursor_%7C_Zed_%7C_Qwen_%7C_Trae_%7C_Kiro-black)](#runs-on)

> Replace attaching ten skills with attaching one. one-for-all is a master orchestrator for any software or hardware project: it refines the request, routes to the right specialists, builds with release gates, ships with an audit trail, and gives actionable legal guidance for 37+ jurisdictions. Zero dependencies. Zero telemetry. Markdown + Python standard library, nothing else.

```
you: /one-for-all build a fintech checkout with refunds and GST
ofa: MODE: BUILD   stack=next   market=IN
     wave 1 (parallel): legal-compliance, security-master
     wave 2: backend-data-master
     wave 3: ecommerce-master
     wave 4 (gate): qa-perf-a11y-master, security-master
     wave 5 (ship): devops-master, docs-master
```

That is the auto-router. You never type which modules to load. The skill picks, runs, gates, and ships.

## Why it exists

Most skills are files you stare at. one-for-all is a workflow with teeth. Every stage leaves a receipt. Every destructive command is blocked by a hook. Every plan is attacked by a critic before you see it. Every ship is gated on performance, security, accessibility, and legal. And when a seventh gate fails three times, the skill escalates to you, not past you.

It is also smaller than the thing it beats. The whole package is a 419 KB tarball, 249 files, pure Markdown and Python stdlib. No pip install. No npm install. No network. Runs on an air-gapped laptop and a cloud sandbox the same way.

## Runs on

| AI runtime | Adapter path | How to load |
|---|---|---|
| Claude Code | `.claude/` | `./install.sh --project .` |
| Codex (OpenAI) | `.codex/` | copy `dist/codex-agents/*.toml` into `.codex/agents/` |
| Gemini CLI | `.gemini/` | see `.gemini/README.md` |
| Cursor | `.cursor/` | see `.cursor/README.md` |
| Zed Assistant | `.zed/` | see `.zed/README.md` |
| Trae | `.trae/` | see `.trae/README.md` |
| Qwen | `.qwen/` | see `.qwen/README.md` |
| Kiro | `.kiro/` | see `.kiro/README.md` |
| any other, or no subagent support | copy `SKILL.md` into the system prompt | the brain is pure Markdown |

Small 3B to 8B local models read the same files; they will not reason like Opus or GPT-5, but the modules they cannot run on scripts are reproduced in-head using `references/14-orchestration-flow.md`.

## Quick start

**Inside Claude Code.** Two lines, any OS:

```
/plugin marketplace add mayureshkhamkar16-arch/one-for-all
/plugin install one-for-all@one-for-all
```

That is it. All 62 slash commands, 60 agents, 46 references and one consolidated 23-language rulebook (`rules/languages.md` plus `rules/common.md`) load in place. Restart Claude Code, then type:

```
/ofa-plan build a landing page
```

Uninstall:

```
/plugin uninstall one-for-all
```

### Alternative one-line installers (outside Claude Code)

Mac or Linux:

```bash
curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
```

Windows (PowerShell):

```powershell
iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
```

Both copy the skill into `~/.claude/skills/one-for-all`, enable commands and agents, touch nothing else. Uninstall by deleting the folder.

### Advanced

Clone and run the full installer (hooks, custom profile, dry run, uninstall):

```bash
git clone https://github.com/mayureshkhamkar16-arch/one-for-all.git
cd one-for-all
./install.sh --project .           # per-project install
./install.sh --minimal --project . # just the Markdown brain, no hooks
./install.sh --dry-run --project . # preview, no writes
./install.sh --uninstall           # remove
```

## What you can tell it to do

- **Plan**: `/ofa-plan <scope>` runs the AG1 clarify gate, researches, and writes a plan to `.ofa/plan-canvas.md`.
- **Build**: `/ofa-build <scope>` dispatches specialist agents in parallel waves per the router.
- **Audit**: `/ofa-audit <path>` runs a full-repo inspection against reference 05 (anti-slop) and reference 09 (security).
- **Harden**: `/ofa-harden <scope>` closes the gaps the audit flagged.
- **Verify**: `/ofa-verify` runs the 14 release gates (G1 through G14).
- **Ship**: `/ofa-ship` writes release notes, bumps version, tags.
- **Incident**: `/ofa-incident <signal>` runs the incident runbook from reference 34.
- **Legal**: `/ofa-legal <market>` returns guidance for one of 37+ jurisdictions.
- **DSA**: `/ofa-dsa <problem>` picks the data structure before the loop, runs Big-O.
- **Diagram**: `/ofa-diagram <question>` picks the right UML or C4 type and writes Mermaid.
- **Doc**: `/ofa-doc <type>` writes BRD, PRD, SRS, HLD, LLD, ADR, RFC, Runbook, Postmortem, API spec, release notes, or onboarding.
- **Learn**: `/ofa-learn suggest` reads your receipts and surfaces the top three usage-based nudges.
- **Council**: `/ofa-council <question>` asks Opus, GPT-4o or o1, and Gemini 2.5 Pro, then tallies.
- **GAN**: `/ofa-gan <plan>` runs generator plus critic plus evaluator, revises until score greater than or equal to 80.
- **Memory**: `/ofa-memory <action>` reads or writes the Markdown memory vault.
- **Only**: `/ofa-only <topic>` narrows to one module (SEO, legal, DSA, design).
- **Caveman, ADHD, ponytail, impeccable**: four output modes; ADHD is the default.

Full list: `commands/`. Full behaviour: `SKILL.md`.

## Is one-for-all self-contained?

**Yes.** Every specialist agent ships with a bundled fallback reference inside OFA. If you also have the standalone `anthropic-skills` bundle (security-master, design-master, motion-master, etc.) installed, OFA detects and prefers the full specialist versions for extra depth. Without them, OFA uses its own inline references which cover ~80% of the specialist's job. Nothing breaks. Nothing silently requires a second install.

- Agents OFA ships natively, no external dependency ever: orchestrator, model-router, plan-generator, plan-critic, plan-evaluator, council, dsa-coach, diagram-maker, archify, understand-anything, build-error-resolver, unslop, brag, legal-compliance, mobile-master, ai-engineering-master, cloud-finops-master, hardware-master, growth-master, voice-agent-master.
- Agents with external-preferred + bundled-fallback refs: security-master, backend-data-master, ecommerce-master, design-master, devops-master, qa-perf-a11y-master, seo-playbook, docs-master, motion-master, creative-studio, prompt-forge, lenisap-bits.

## What makes it different

- **Auto-router brain**: `scripts/route.py` reads the free-text task and picks modules. You stop choosing.
- **Receipts**: every stage appends to `.ofa/receipts.jsonl`. An audit trail you did not have to build.
- **Adaptive profile**: `scripts/learn.py` reads the receipts and tunes session defaults to your actual usage.
- **GAN plan review**: generator (XL), critic (L), evaluator (M). Two rounds default, three with `--deep`. Roughly 70% cheaper than three-XL review at the same score threshold.
- **Multi-model council**: `scripts/council.py auto` calls Anthropic, OpenAI, and Google in one shot, via `urllib`. Missing keys degrade gracefully.
- **Legal pack for 37+ jurisdictions**: EU 27, UK, US federal and 15 states, CA, AU, NZ, BR, MX, AR, CL, CO, JP, KR, CN, SG, TH, ID, VN, PH, MY, UAE, KSA, QA, IL, TR, RU, ZA, NG, KE, EG, CH, NO, IS, LI.
- **14 UML diagrams, C4, ERD, DFD, BPMN**: Mermaid first, PlantUML and D2 for what Mermaid cannot draw.
- **12 professional document templates**: shipped, not described.
- **DSA coach**: 22 patterns, 12 structures, complexity reflex, per-language pitfalls for 8 languages.
- **Any-AI compatibility**: pure Markdown brain, standard-library Python, zero dependencies. Portable to any runtime.
- **Four output modes**: ADHD default for action-first replies, caveman for telegraphic, ponytail for lazy-senior-dev, impeccable for formal.
- **Destructive-command hook**: `rm -rf /`, `git push --force` to main, and ten more patterns refused unless you opt in with `OFA_GUARD_ALLOW`.
- **CI text hygiene**: no em-dashes, no emojis, English grammar enforced on every push.

## Footprint

Numbers from `scripts/bench.py` on 2026-12-08. Reproducible on your checkout.

| What | Value |
|---|---|
| Tarball | ~520 KB |
| Files | 356 |
| References | 46 |
| Agents | 57 |
| Slash commands | 56 |
| Scripts | 38 (Python stdlib only) |
| Dependencies | 0 |
| Network calls on install | 0 |
| Telemetry | 0 |

## Measured performance

Runs cold on a shared cloud container; your machine likely faster.

| Metric | Value |
|---|---|
| Route p50 | 35 ms |
| Route p95 | 45 ms |
| Lint full tree | 561 ms |
| Gate pass rate | 247/327 (75.5%) |

Regenerate with `python3 scripts/bench.py`. No comparisons with other tools; OFA competes on breadth.

## Install options

```
./install.sh [--project PATH] [--minimal] [--no-hooks] [--dry-run] [--doctor]
             [--uninstall] [--set-author NAME] [OFA_ALLOW_ROOT=1]
```

See [INSTALL.md](INSTALL.md) for the eight runtime sections, hook toggles, and the per-project override trick.

## Security promises

- Zero dependencies - standard library only, no `node_modules`, no `pip install`, no venv.
- No telemetry at run time - nothing phones home.
- No root execution unless `OFA_ALLOW_ROOT=1` is set.
- Destructive commands guarded by a PreToolUse hook.
- Credentials never written to logs.
- Quick-install scripts fetch the repo tarball from GitHub once, then run offline. Audit the two files (`quick-install.sh`, `install.ps1`) before running; they are short.

Full threat model: [SECURITY.md](SECURITY.md).

## Contributing

Pull requests welcome. CI runs `scripts/lint_text.py` (no em-dashes, no emojis) and `scripts/check_suite.py` on every push. Agent specs live in `agents/*.md`; the Codex `.toml` and Claude subagent files are generated by `scripts/export_agents.py`. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Versioning

Semantic. The current line is 2.x; see [CHANGELOG.md](CHANGELOG.md). Minor versions add modules and stay backward compatible with your `.ofa/` state. Patch versions fix wiring.

## License

MIT. See [LICENSE](LICENSE).

## Credits

Built by [Mayuresh Khamkar](https://github.com/mayureshkhamkar16-arch). Pattern ideas drawn from Claude-BugHunter, unslop, obsidian-skills, i-have-adhd, marketingskills, memsearch, brag, last30days-skill, Emil Kowalski's design engineering work, and the Impeccable design playbook. None of their code; all of their lessons, credited where used.

## Star history

If the skill saved you a week, star the repo. That is the only metric the skill asks for.
