# Changelog

All notable changes to one-for-all are documented in this file.

This project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.8.0] - 2026-12-25

### Added
- Agent power words (references/14 OF-11): orchestrator, factory, spawn, swarm, roles, worktree, model routing, advisor, token efficiency, self-healing, compaction, evals and RSI, each mapped to the one-for-all mechanism that does it, with a limit and a proof. The orchestrator follows them: spawn only for independent parts, at most 5 agents a wave, a worktree per same-wave code writer, max 3 self-heal loops.
- Small models for small work in Claude Code: `archify`, `understand-anything`, `visual-receipts`, `benchmark-suite` and `skill-finder` run on `model: haiku`.
- Bundled prompt-forge summary gains the power-word rules and five ready lines.
- Built into the process, no command needed: the shared agent brain (all 85 exported agents) carries the spend rules, every context packet gets a `budget` (model class, may_spawn, max_fix_loops) set by the orchestrator, and the prompt-forge and ai-engineering-master agents apply the power words on their own.

### Changed
- Reference 35: Claude Code `/advisor` is deprecated and turns off on 2027-01-05 (2027-01-20 for some enterprise and cloud accounts); the reference now routes by model class with one strong main model plus small-model subagents. Removed a third-party credit line.

### Fixed
- Specialist count: SKILL.md, the plugin and package descriptions and the site meta tags said 85; the roster has 86.
- `scripts/speed.py` timing harness no longer swallows errors silently: it counts them and writes `errors` next to `seconds`, so `slop_scan.py scripts` reports 0 errors as the README states.

## [3.7.0] - 2026-12-18

### Added
- Pinned, checked install: `quick-install.sh` and `install.ps1` download the release archive for their own version and refuse it unless it matches the release `SHA256SUMS`; `--dry-run` lists every file, hook and setting, `--list`, `--tool X`, `--uninstall` and `--rtk-hook` (PowerShell: `-DryRun`, `-List`, `-Tool`, `-Uninstall`, `-RtkHook`). The release workflow now builds the tarball, the zip and `SHA256SUMS`.
- One install engine for every AI tool: `scripts/adapters.py` (one table: list, plan, install, uninstall, doctor per tool) with tiers A, B and C and a dated source per path in references/69. UNVERIFIED tools get a manual step, never a write. A user's file at an OFA path is kept aside and put back on uninstall; links are never followed; one install at a time per home folder.
- `ofa_manage.py uninstall --purge` (used by both one-liners) leaves the home folder as it was: companions, rtk, OFA's backups and state, the chat zip and the folders the install created go; settings come back byte for byte.
- `doctor.py --install`: PASS or FAIL per component and per tool, a one-line fix for each FAIL, exit 1 on any failure.
- rtk as a startup companion: pinned v1.4.0 with SHA-256 per platform, verified before write; one SessionStart line (`rtk active` or `rtk missing (fallback: token_saver)`); its Claude Code hook only with consent, backed up first, undone with `companions.py rtk-hook off`.
- Branch audit: `agents/audit.md`, `/ofa-audit` (branch, default) and `/ofa-audit deep`, and the stdlib `scripts/audit_branch.py` (8 checks, Clean, Minor or Blocking, exit 1 on Blocking).
- Search visibility suite: references/68 (SEO, AEO, GEO, AIO; every claim dated and graded A to X or UNVERIFIED), `/ofa-seo`, `/ofa-aeo`, `/ofa-geo`, `/ofa-aio`, the AI visibility prompt set template, gate G6 split into G6a to G6d.
- grill-me modes (new idea, change, pre-launch, business), answers from the codebase with quoted evidence, an exit condition that gates planning, and a decision log template; references/67 maps the dev workflow (worktree check, per-task spec then quality review, finish a branch with `/ofa-finish`).
- Self swarm: `scripts/self_swarm.py`, 500 seeded personas in 12 groups (first-time, senior, locale and RTL, accessibility, low-spec, hostile, chaos, perf, fuzz, regression, contract, 30 AI-tool personas), each in its own temp home; `--tags install` for CI. `gold/lifecycle.sh` and `gold/lifecycle.ps1` run install, doctor, uninstall, a zero-leftover check and reinstall; the `lifecycle` workflow runs them on Ubuntu, macOS, Intel macOS, Windows (PowerShell 7, 5.1, Git Bash), Debian, Fedora and Alpine with SHA-pinned actions.

### Fixed
- The installers accepted any version text that only started like a version; now only `vX.Y.Z` passes, before any download.
- A settings file with an unexpected shape (hooks as a list) crashed the hook installer; it is now left unchanged with a message.
- Hook uninstall left `settings.json.bak-*` files and an empty `settings.json` behind; backups now live in `~/.one-for-all/backup/` and a file OFA created is removed.
- The rtk presence probe wrote rtk's history database into the user's home; it now runs in a throwaway folder.
- Requests such as "aparezca en ChatGPT" did not reach `/ofa-geo`.

### Changed
- rtk moves from v1.3.0 (installer script) to v1.4.0 (release archive checked by SHA-256 per platform). Its Claude Code hook is no longer wired by a plain install, because `rtk init -g` edits your global settings: pass `--rtk-hook` (PowerShell: `-RtkHook`), set `OFA_RTK_HOOK=1`, or run `companions.py rtk-hook on`. The hook is refused while `rtk` is not on PATH.
- Every skills folder now gets the skill without `.codex-plugin/skills` and `.claude-plugin/plugin.json` (3.6.6 rule), applied once in `scripts/adapters.py`.
- `ofa_manage.py uninstall --purge` removes the hooks first and stops if that fails, and deletes `~/.ofa-python` only when this install fetched it.
- THIRD_PARTY_NOTICES: rtk listed as downloaded at install (URL, Apache-2.0, pinned version); obra/superpowers and adewale/audit-skill credited (MIT, ideas rewritten).

## [3.6.6] - 2026-12-14

### Fixed
- OpenCode loaded the short entry file made for the Codex plugin instead of the full skill, because it also searches hidden folders. The installers and `ofa_manage.py repair` now leave that file out of every skills folder. The Codex plugin is unchanged.
- The README's chat zip link answered 404 for the first minutes of every release. A release is now published together with its zip.

### Added
- CI installs the real Codex, Gemini CLI, GitHub Copilot CLI, OpenCode and Qwen Code, runs the one-line installer and fails unless each tool finds the full skill. It also installs the Codex plugin.

## [3.6.5] - 2026-12-14

### Fixed
- Updating by pasting the link on Mac or Linux: one-for-all's own safety guard blocks a download piped into a shell, which was the line the README gave the AI. The README and `self_update.py upgrade` now download the installer first and then run it, which the guard allows. The guard itself is unchanged.
- Pasting the link in a Claude Code cloud session: the README now tells the AI to use the skill right away in that session and how to keep it for every cloud session. The short `/ofa-*` commands and hooks need a new session, which a cloud machine does not keep.
- Release notes showed 490/491 suite checks on a clean release, because the tests ran first and left cache folders behind. The suite check now runs first. A later push to main keeps the release evidence in the notes instead of removing it.

### Changed
- CI uses 4 macOS machines per run instead of 8, half of them Intel, and runs a check again by itself when GitHub had no machine for it. GitHub cancels checks that wait 15 minutes. The same install routes still run on Linux, macOS and Windows, now checking every command and agent by name, plus one that installs as root on Ubuntu 24.04 like a cloud session.

## [3.6.4] - 2026-12-14

Update from 3.6.3 or older: run the one-line installer again, then start a new session.

### Fixed
- Claude Code loaded one-for-all twice after a one-line, npm or clone install: 106 commands as both `/ofa-*` and `/one-for-all:ofa-*`, every agent twice, every hook twice. Newer Claude Code versions also load a skills folder that holds `.claude-plugin/plugin.json` as a plugin. Every installer, and `ofa_manage.py repair`, now leaves that file out of the Claude Code skills folder. Plugin installs are unchanged.
- `--no-hooks` and `OFA_PROFILE=off` had no effect on those versions, because the plugin copy still ran every hook.
- The installer says so, with the command to run, when one-for-all is also installed as a plugin.
- `npx one-for-all-suite` works where Python is named `python` or `py`, or where `python3` only opens the Windows Store.
- `ofa_manage.py uninstall` left every hook in `settings.json` and still said they were removed. It now takes the hooks out first, and moves nothing when that fails.
- The skill picker no longer answers the pasted `install this skill <link>` line or Claude Code's own background notices.

### Changed
- CI installs by every route on Linux, macOS and Windows, starts the real Claude Code and fails unless each command, agent and hook loads exactly once.

## [3.6.3] - 2026-12-14

### Fixed
- Agents on machines without `python3`: subagents never saw which Python to use, so the scripts in their steps failed. The session start now gives every Bash command, subagents' included, a working `python3`, and every subagent is told where Python is.
- Hooks skip a `python3` that exists but does not run (a version manager with no version set, for example) instead of failing on it.
- Six tests that failed only on Windows (short folder names, spaces in paths, open files).

### Changed
- ponytail is pinned to its newest version.
- CI installs the real rtk and the real plugin, hides Python on Linux, macOS and Windows, and runs the whole suite on the private Python.

## [3.6.2] - 2026-12-14

Update from 3.6.1 or older: run the one-line installer again in a normal terminal. 3.6.1 could block every prompt and command.

### Fixed
- 26 of the 35 hook commands in `hooks/hooks.json` (22 in `.codex-plugin/hooks.json`) had the hook id inside the quoted script path, so `python3` could not find the file and exited 2, which Claude Code reads as a block on prompts and tool calls. The id is now a separate argument, and a test checks that every hook command points at a real script.
- Installing, reinstalling or uninstalling the hooks deleted every variable in the `env` block of the user's `settings.json`. Only `OFA_SKILL_DIR` and `OFA_PYTHON` are touched now, and settings with a BOM or non-English text survive.
- Hooks no longer depend on a command named `python3`. The installers pick a Python 3.8+ that really runs (Windows ships one that only opens the Store), and `hooks/py.sh` uses it. A missing Python or script exits 0, so a broken install cannot block a tool call.
- Windows without Git Bash: the installer writes all 35 hooks as direct Python calls instead of `sh` commands, which PowerShell could not run.
- `install.ps1` works in Windows PowerShell 5.1 when a program writes to stderr, downloads much faster there, and no longer changes `$ErrorActionPreference` in the window it was pasted into.
- Safety guards: recursive deletes of the home folder, a drive root, `C:\Windows` or a user folder are blocked in every flag order (`rm -fr`, `rm -r -f`, `Remove-Item -Recurse`, `rd /s`); the command guards also check the PowerShell tool; `.env`, secret and test-file rules understand backslash paths.
- Scripts read and write text as UTF-8 on Windows, `route.py` prints `/` paths there, and `doctor.py` no longer reports 43 missing scripts on a healthy Windows install.
- Tests and self-tests no longer touch the developer's real home folder. On Windows the fake home set only `HOME`, so `ofa_manage.py --selftest` removed the real hooks and the installer tests rewrote the real `settings.json` and `~/.gemini/commands`; on every system a set `CLAUDE_CONFIG_DIR` sent the installer tests to the real config. Tests now share `gold/tests/fake_home.py`, and `test_home_isolation.py` fails when a test or self-test fakes only half of the home or writes outside it.

### Added
- No Python needed. When a machine has none, both installers (and the session-start hook of plugin installs) download a private CPython 3.13 into `~/.ofa-python`, pinned and checked by SHA-256, with no admin rights and no change to PATH, so hooks, scripts, companions and workflows all run. `OFA_NO_PYTHON=1` skips it. Where `python3` does not run, the session start tells the AI which Python to use.

### Changed
- Companions (ponytail, caveman, i-have-adhd, rtk) install without git: pinned downloads checked by SHA-256, three tries plus curl, and another try at the next session start (at most once an hour) until all are there. On Windows rtk is the pinned release zip instead of winget. A skill already installed as a plugin is not added twice. rtk is wired in only when its folder is on PATH.

## [3.6.1] - 2026-12-13

### Changed
- Docs brought up to date with 3.4 to 3.6: README (asking once after research, live handoff, pre-launch audit, live law checks, design bar and source library, chat installs by pasted line in "Runs on", proof numbers 769 tests, 492 checks, 45 routing prompts, SKILL.md 199 lines), all 8 translated READMEs (counts 85, 106, 90; the old zip paragraph removed; pipeline steps; a "new in 3.6" section), GETTING_STARTED, TROUBLESHOOTING, the landing page (85 experts, handoff), and the `/ofa-go`, `/ofa-start`, references 25 and 60 question flow.

## [3.6.0] - 2026-12-13

### Added
- `/ofa-prelaunch` (106 commands) and two playbooks (416): `prelaunch-security-audit`, a four-step audit of the user's own app (intake in one message, one code pass written to a git-ignored `AUDIT.md`, approved fixes only with evidence, a human checklist and a one-screen launch verdict) across 13 areas from secrets to mobile builds, with masked secrets, no destructive tests, CAN'T VERIFY instead of guessing about live settings, and "do this on your live app" steps; and `privacy-consumer-launch-check`, 28 checks on children's data, consent, trackers, email, user rights, breach plans, subscriptions, licences, AI disclosure, accessibility, terms and dark patterns, fixing what code can and listing the rest for a lawyer. The verify stage runs both before a public launch; open Critical or High findings block it.
- Live law check per country: references/09 now requires, before advice that ships and before every launch, a search of the regulator, official gazette or legislature for each country that applies, recording the source, date checked and a VERIFIED, REPORTED or UNVERIFIED tag; the legal packs are a starting point, never the final word. `privacy-consumer-launch-check` resolves every country and checks each against its current law.
- A Disclaimer section in the README: provided as is under MIT, not professional advice, the user is responsible for what they build and for local law, trademarks belong to their owners, and a takedown path for rights holders. Reference 66 now requires respecting each site's terms and robots.txt.

## [3.5.0] - 2026-12-13

### Changed
- Questions once, after research: the first prompt is drafted into a brief and researched with no questions; then `grill-me` sends one message with every open decision of the task, each with a recommended answer (loop step 5, AG1). The user answers any, says "yes" to accept the rest, or skips. Answers go to `.ofa/decisions.md` and the brain and are never asked again. A skipped question is asked once, only when the stage that needs it cannot proceed without it. After that, questions come only on a failure or a change of scope. Trivial work skips it; unattended runs take the recommended answers. A deliberate `/ofa-grill` keeps the round-by-round interview.
- Design bar raised: `design-critic` approves at 98/100 with no axis below 9 (was 75 and 6); `design-jury` ships at an average of 9.8 with no persona below 9 (was 7.5 and 5). `design-master` allows up to 5 revision rounds, then shows the user the best draft, its scores and what is left instead of lowering the bar.

## [3.4.0] - 2026-12-13

### Added
- Live session handoff: `scripts/handoff.py` and a `handoff` Stop hook keep `.ofa/handoff.md` current after every turn from the transcript, with no model tokens (incremental, under a second on a 90 MB transcript). It holds the branch, last commit, uncommitted files, last request and reply, open todos, files edited, pull request links, recent commands with failures, and every request verbatim. Secrets are redacted and the file is git-ignored. `compact-restore` now injects its current state on compact, resume and every new session, so the next session continues without rereading the chat; the previous session's handoff is archived to `.ofa/memory/handoffs/`. 35 hooks.
- `/ofa-handoff` (105 commands): show the handoff, or in chats without hooks write the same document once as a paste-ready block, and load a pasted one.
- Design source library (reference 66, section 1b): about 150 sources by layer for the design agent: section and component galleries, component libraries with prompts, text and UI animation, scroll and 3D prompt packs, design systems as files, backgrounds, interface sound, free fonts, paid foundries, pairing and lookalikes, logos and branding, optional add-ons, AI generators. Paid sources are marked; prompts behind copy buttons are read as data; code and fonts ship only under a licence that allows it. `design-master` reads the user's screenshots in `.ofa/inspo/` first.

## [3.3.0] - 2026-12-12

### Changed
- Chat AIs (Claude web or desktop, ChatGPT, Gemini) install with the same pasted line as terminal AIs: `install this skill <link>`. The AI fetches, rebuilds and checks the skill in its own sandbox and hands it over to save once; users no longer download or unzip a file. README, INSTALL.md, TROUBLESHOOTING.md and all 8 translated READMEs now say so; the release zip stays only as an offline fallback.
- Five near-duplicate playbooks merged into their stronger twin, so every playbook covers one job: accessibility testing into `accessibility-audit`, security testing in CI into `security-scan`, competitive report into `competitive-analysis`, living docs into `docs-governance`, and the refactor workflow into `refactoring-safely`.
- Model defaults updated to current ids: Anthropic XL `claude-opus-5-5`; OpenAI `gpt-6-astra`, `gpt-6.2-sol`, `gpt-6-luna`, `gpt-6.1-terra`; Google `gemini-pro-latest`, `gemini-flash-latest`, `gemini-flash-lite-latest` (`scripts/model_pick.py`, `scripts/council.py`, `model-router`).
- Idea credits moved out of the docs into one place, `THIRD_PARTY_NOTICES.md`; license texts unchanged.
- Counts corrected everywhere: 85 specialist agents (`skill-finder` and `language-reviewer` added to the README list), 104 commands, 414 playbooks. A dead `/ofa-translation-jury` entry was removed from reference 62.

### Added
- Every agent remembers and stays lean: the shared brain block in all 85 agents now starts with project recall (`brain.py ask`), loads the minimum, reports lean without cutting deliverables, and leaves decisions for the next agent. A new `agent-contract` SubagentStart hook (34 hooks) gives the same contract to every other subagent, built-in or user-made, at no cost to OFA's own agents.
- 20 commands for agents and scripts that had none: `/ofa-library`, `/ofa-rules`, `/ofa-api`, `/ofa-ci`, `/ofa-fix-build`, `/ofa-mobile`, `/ofa-ai`, `/ofa-git`, `/ofa-slice`, `/ofa-deprecate`, `/ofa-deepen`, `/ofa-context`, `/ofa-model`, `/ofa-store`, `/ofa-hardware`, `/ofa-creative`, `/ofa-ground`, `/ofa-responsive`, `/ofa-specify`, `/ofa-browser` (104 in all).
- `references/66-design-galleries-walkthrough.md`: a directory of modern design galleries by category (award sites, landing pages, SaaS, app flows, single sections, components, e-commerce, dark mode, type, colour, brand, mood boards, motion and 3D, email) and a mandatory walkthrough before any concept or code: lock the essence, name the category default to beat, study 6 to 10 live examples across 3 galleries, borrow 2 principles, refuse 1 cliche, name a signature move. `design-master` step 1, `/ofa-design-3` and `unslop` run it; `design-critic` fails a draft without it.
- New anti-slop checks (ideas rewritten in our own words, sources credited in THIRD_PARTY_NOTICES.md): logo-swap test, structure test, no invented proof, severity gate, written overrides, token limits, variety rules, designed dark mode.
- Your way wins: `scripts/prefs.py` and `/ofa-prefs`. Plain words ("no gates", "just warn", "skip tests", "no juries", "auto approve", "stop suggesting", "skip the design stage", "normal path") turn into saved settings per project or globally; presets `vibe`, `daily` and `team`. `pipeline.py` and `merge_reports.py` record relaxed gates as waivers instead of blocking. No preference keeps the normal path.
- Skill picker: `scripts/suggest.py` as a UserPromptSubmit hook offers the best agents, playbooks and commands for each new task; quiet on follow-ups, repeats and slash commands.
- Playbook library: 414 playbooks in 11 categories under `library/` (agents, architecture, backend, data, devops, frontend, growth, media, operations, quality, security), searched by `scripts/library.py` and added to the router's LOAD list. Includes Manim, Remotion, canvas film, kinetic type, editing, captions, voiceover and Blender playbooks used by `motion-master` and `creative-studio`.
- Rules: 11 more languages (C plus plus, Angular, Vue, Nuxt, React Native, F sharp, Perl, Elixir, Scala, Svelte, web platform) and topic files (security, testing, patterns, performance) for every language; `rules_pick.py` loads the topics a task asks for and matches whole words only.
- 24 new hooks (33 in all): secret leaks, `--no-verify`, pushes to main, foreground dev servers, stray docs, oversized writes, MCP audit log, auto-format, debug leftovers, slop scan, failure streaks, compaction save and restore, stack detection, test and leftover reminders, notifications, session summary. Each can be turned off by id; Codex gets a filtered `.codex-plugin/hooks.json`.
- `skill-finder` agent, `/ofa-find-skill` and `scripts/skill_finder.py`: best skills for a need from this repo, installed skills, Anthropic's official skills and GitHub, with a scan before any outside install.
- rtk joins ponytail, caveman and i-have-adhd as a pinned companion (checksum-verified installer, Apache-2.0 edition, `OFA_NO_RTK=1` to skip).
- Every playbook and rule file was checked against current releases and official sources (about 3,000 claims; npm, PyPI, Maven, RubyGems, project changelogs and source, and local runs of ffmpeg, Go, tsc and Playwright). About 110 claims were corrected, among them Next.js 16, SvelteKit 3, React Native 0.87+, Laravel 13, Quarkus 3.31, Helm 4, gitleaks 8.19+, Terraform S3 locking, Prisma 7, Blender 5 and three.js `HDRLoader`. Numbers that could not be sourced (tax record retention) were removed. `skill_finder.py` caches GitHub searches for a day.
- `gold/tests/test_control_layer.py`: contract tests for every playbook and rule file plus the new scripts and hooks.
- `references/domains/motion-design-pro.md`: prompt-motion.com and capish.in as motion inspiration galleries, plus a style-pick gate.

## [3.2.0] - 2026-12-11

### Added
- The one-line installers (`quick-install.sh`, `install.ps1`) now also install for Qwen Code (`~/.qwen/skills/` and the `/ofa-*` commands in `~/.qwen/commands/`), Hermes (`~/.hermes/skills/`), and Kimi Code, OpenClaw, CodeBuddy and Qoder, which all read `~/.agents/skills/`. Each folder was checked in that tool's own source (npm packages of Kimi Code 2.10, Qwen Code 0.29, OpenClaw 2026.12.8, CodeBuddy 2.191 and Qoder 1.1.110, and the Hermes Agent repository) before it was added. `ofa_manage.py` lists, repairs and uninstalls the new pieces.

## [3.1.1] - 2026-12-11

### Fixed
- Installs honour `CLAUDE_CONFIG_DIR`. Claude Code reads its user config from that folder when it is set, but the installers wrote to `~/.claude`, so the install finished and nothing loaded. `quick-install.sh`, `install.ps1`, `install.sh --doctor`, the hook, command, agent and companion installers, `ofa_manage.py` (list, repair, profile, uninstall) and the token saver now use `CLAUDE_CONFIG_DIR` when set and `~/.claude` otherwise. A test installs into a custom config folder and checks that nothing lands in `~/.claude`.

## [3.1.0] - 2026-12-11

### Added
- Agents talk to each other: `scripts/agent_bus.py` is a team channel every specialist can use in any AI tool (ask and wait for an answer, reply, hand off, post findings and decisions, raise a blocker). Ids stay unique under parallel writers, `board --gate` stops a stage while a blocker is open, and every exported agent carries the channel rules. `/ofa-bus`, references/14 OF-10, a SessionStart line when the channel has open items.
- Learning across sessions: `scripts/session_learn.py` keeps the corrections you state in a session as lessons with a confidence score that grows each time you repeat them in another session. Only trusted lessons load at session start, ranked by project and stack, inside a 1200-character budget. Secrets are never stored; untrusted lessons expire after 90 days. `/ofa-lessons` lists, adds, trusts and forgets them.
- Setup security scanner: `scripts/agent_scan.py` checks CLAUDE.md, AGENTS.md, GEMINI.md, rules, skills, agents, commands, hooks, settings, MCP configs and Codex config for plain-text secrets, prompt injection, hidden text, open permissions, risky hook commands and unpinned or plain-http MCP servers, with severities S1 to S4. Runs in CI on every push. `/ofa-agent-scan`, `docs/security-guide.md`.
- Install care: `scripts/ofa_manage.py` lists every installed piece with changed or missing files, repairs them, uninstalls with a full backup, switches between the full and a 22-agent core profile, and suggests the commands that fit a task. Every installer records the install; `OFA_AGENTS=core` installs the core profile. `/ofa-manage`.
- Hook controls: `OFA_DISABLED_HOOKS` turns off single hooks by id, `OFA_SESSION_CONTEXT_MAX` caps the style text added at session start.
- Native Codex plugin: `codex plugin marketplace add mayureshkhamkar16-arch/one-for-all`, then `codex plugin add one-for-all@one-for-all`. Codex refuses the skill path `./` that Claude Code uses, so `.codex-plugin/plugin.json` and a short entry skill are generated from the Claude manifest by `export_agents.py` (CI fails on drift). Checked with Codex CLI 0.177.1: the plugin installs with 1 skill and all 9 hooks, and a plain copy in `~/.agents/skills` still shows the skill once.
- Gemini CLI commands: when `~/.gemini` exists, every installer also writes each `/ofa-*` command in the TOML format Gemini CLI reads.
- `language-reviewer` agent: reviews changed code as a senior native of its language, loading only the matching rules packs; routed for idiomatic and per-language review requests.
- `/ofa-issue`: GitHub issue triage with a verdict, evidence and a draft reply per issue; nothing is posted without a yes.
- Releases list their evidence (tests, suite checks, setup scan, chat zip file count and unpack check) for the exact commit, and publish to npm as `one-for-all-suite` when the `NPM_TOKEN` secret is set. The npm package now carries every file the installers need.
- `TROUBLESHOOTING.md` and `docs/self-hosted-models.md`.

### Changed
- Worldwide framing: e-commerce, design, guide, checklist and legal defaults name the market's own payment methods, tax types and laws instead of assuming India; India keeps its full packs as one region among many.

### Fixed
- `agent_bus.py post` put a `--kind` given before other flags into the message text; options are now read before the text, and bare numeric ids (`resolve 3`) work.

## [3.0.3] - 2026-12-11

### Changed
- The line to paste into any AI is now just `install this skill <link>`. The README note tells AI agents that the skill, commands, agents and hooks are one unit and to run the official installer, in Claude Code too.
- The claude.ai zip ships `references/` and `agents/` as real files (183 of them) and only the rest in 5 packs, so claude.ai shows a normal skill instead of a list of text files, and those files work even without code execution. The build stays 8 files under the 200 limit.

### Fixed
- The claude.ai zip left out 25 files (`.github/`, `docs/`, `cli/`, `.claude/`, `package.json`), so it rebuilt 604 of the repository's 629 files. It now packs every tracked file, ships a SHA-256 `MANIFEST.txt`, and `unpack.py` checks every rebuilt file against it, printing `N/N files verified` or naming each missing or changed file and exiting 1. The skill runs the unpack by itself at the start of each conversation; the text packs exist only because claude.ai allows 200 files per skill.
- The installers count the files of every copy they make and stop with an error if any copy is short, and print the verified count.

### Added
- Releases publish themselves: a push to main with a new version in `.claude-plugin/plugin.json` creates that GitHub release with its CHANGELOG notes and attaches the claude.ai zip, so the README zip link always serves the latest version.
- Chat AIs with code execution that are given the link rebuild and verify the skill, then hand the user the zip to save as a skill.
- `/one-for-all <verb> <task>` runs any `/ofa-<verb>` command straight from the skill, so commands work in claude.ai chat and in a synced skill before the full install.
- The same zip uploads as a skill in ChatGPT (Skills under Plugins) and Gemini (Skills page), so one upload per account covers every chat there too; README, INSTALL and the installers say where.
- The npx installer (`install.py`) also leaves `one-for-all.zip`, so every install path gives the Claude app chat upload.
- Without code execution, Claude reads any packed file as plain text right after its `@@@OFA-FILE <path> utf-8@@@` line, so commands and every other file work there too.
- The synced claude.ai copy also reuses a plugin install, and neither it nor SKILL.md offers `install.sh` in a cloud session, whose machine is thrown away.
- All installers also write `one-for-all.zip` to `~/Downloads` and print where to upload it, so one install covers the Claude desktop app's Code tab and, after one upload in Settings, its chat on every device. When the full install is present, the uploaded copy that the Claude app syncs into Claude Code uses it instead of unpacking a second copy; without it, the synced copy offers `install.sh` once.

## [3.0.2] - 2026-12-10

### Added
- Paste the repository link into any AI: the top of the README now tells an AI agent what to do. Agents that can run commands run the one-line installer; chat AIs that can only browse read `SKILL.md` from the link and fetch every file it names from `raw.githubusercontent.com` (or unpack the release zip with code execution). `SKILL.md` states the same for link-only use. The README opens with one line to paste into any AI ("install this skill with everything ... <link>"); a fresh Claude Code given that line installed the full skill, 77 commands, every agent, the hooks and the copies for Codex and Cursor. With the bare link, careful AIs copy only the skill folder, so `SKILL.md` now offers the rest of the install once on first use.

### Fixed
- `./install.sh` on a clone installed only commands and hooks: no agents, no skill folder outside the clone, no other AI tools, and it refused to run as root, so an AI that cloned the repo in a container got a partial install. A user-level `./install.sh` now runs `quick-install.sh` on the checkout and gets everything; a checkout cloned straight into `~/.claude/skills/one-for-all` is left in place. `--project` now copies the agents too. `quick-install.sh` takes `OFA_PROFILE=standard|minimal|off`.

## [3.0.1] - 2026-12-10

### Added
- Speed engine: `scripts/speed.py`, agent `speed-engineer`, `/ofa-speed` (reference 65). `scan` finds slow patterns (N+1 awaits, blocking I/O in handlers, effects without deps, regex and lookups in loops, queue pops from the front, eager images, blocking head scripts) and `--fix` lazy-loads images. `profile` runs a Node or Python command and lists the hot functions. `record` saves the original's answers for a function or command, `check` replays them and runs fresh inputs through the original and the rewrite side by side, `bench` times both interleaved, and `gate` passes only on identical answers, a measured speed-up and no fix-level pattern left. `restore` puts the original back. Covered by `gold/tests/test_speed.py`.
- Swarm perf checks: render-blocking head scripts, images without width and height, eager images below the fold, too many asset requests, heavy JavaScript and static assets without long cache headers.
- One line installs everywhere: `quick-install.sh` (Mac, Linux) and `install.ps1` (Windows) also put the full skill in Codex and Gemini CLI (`~/.agents/skills`, plus the Codex agents), Cursor, GitHub Copilot and OpenCode when they are installed. CI runs the installer on Linux, macOS and Windows.
- The claude.ai zip is documented for ChatGPT and other chat AIs with file upload and code execution.
- Router sends "make it faster", "too slow", "hot path", "N+1", "p95" and similar prompts to `speed-engineer`.

### Fixed
- Installers kept the previous copy as `one-for-all.bak` inside the skills folder, so Claude Code loaded the skill twice. Backups now go to `~/.ofa-backup/`, and an old `.bak` is moved there.
- Hooks never worked: Claude Code passes the tool call as JSON on stdin, but `hooks.json` read `CLAUDE_TOOL_INPUT_*` environment variables that do not exist, so the destructive-command guard never blocked and the text lint never ran. The guard and the new PostToolUse hook now read stdin, and `OFA_HOOK_PROFILE=off` (documented but missing) now turns every hook off.
- claude.ai refused the skill zip ("Zip contains too many files (maximum 200)"). `scripts/build_claude_ai.py` builds a 28-file upload: SKILL.md with a short note, LICENSE.txt, `unpack.py` and plain-text packs holding every other file (claude.ai also drops archives inside an upload, so a nested zip does not work). On first use Claude runs `unpack.py`, which rebuilds the skill in `/tmp/one-for-all` byte for byte. Every release gets it attached by `.github/workflows/release.yml`. Covered by `gold/tests/test_build_claude_ai.py`.
- Test swarm covers every screen: each of the 200 personas has a width, assigned round-robin over all 14 from 280px to 5120px instead of a random pick from six. New `responsive` checks lint the served HTML and CSS for device-breaking rules, and `--deep` renders the page at each width with `viewport_audit.py`, naming the personas on any width that breaks. The report adds coverage per device.

## [3.0.0] - 2026-12-10

Idea to tested, deployable product in one gated pipeline.

### Added
- Output style on at session start: `scripts/style_boot.py` SessionStart hook prints the chosen style (`.ofa/style`, `OFA_STYLE`, default combo). Plugin hooks now resolve `CLAUDE_PLUGIN_ROOT`; the one-line installer now installs hooks.
- Companion skills: `scripts/companions.py` installs ponytail, caveman and i-have-adhd at pinned commits during install; opt out with `--no-companions` or `OFA_NO_COMPANIONS=1`.
- One pipeline: `scripts/pipeline.py` (start, next, done, status) with gates that refuse to advance; `/ofa-go` for anyone, any language, broken or voice prompts (reference 60).
- Hackathon mode: HACKATHON route mode, `/ofa-hack`, stages timeboxed to the event length, demo path first.
- 200-persona test swarm: `scripts/swarm.py`, agent `test-swarm`, `/ofa-swarm` (reference 57). Built-in security, injection, CORS, cookie, error-leak, rate-limit, load, perf, a11y, SEO, i18n, link and robustness checks; deep mode runs semgrep, osv-scanner, gitleaks, nuclei, ZAP, lighthouse and axe when installed; report, fix queue, merge_reports output; refuses public targets without `--i-own-this`.
- Deterministic slop gate: `scripts/slop_scan.py`, agent `slop-guard` (always on for BUILD, UPGRADE, HACKATHON), `/ofa-slop`. Design rules, the interaction floor, code-slop rules and a duplicated-block detector that enforces reuse.
- Combined design layer (reference 59): ideas from impeccable, taste-skill, frontend-design, emilkowalski/skills, vercel-labs/web-interface-guidelines and ui-ux-pro-max, rewritten with credit.
- Project brain: `scripts/brain.py`, agent `project-brain`, `/ofa-brain` (reference 58). Obsidian-ready vault, code import graph, linked stores, learned preferences, layered recall.
- Token economy: `scripts/token_saver.py`, `/ofa-squeeze` (reference 56). Squeezes tool output, keeps errors verbatim, never compresses deliverables, auto-detects caveman, ponytail, i-have-adhd and headroom.
- SEO competitor gap: `scripts/seo_gap.py`, agent `seo-gap`, `/ofa-seo-gap`.
- Self-update: `scripts/self_update.py`, agent `self-update`, `/ofa-update` (reference 61).
- CLI verbs: `go`, `next`, `done`, `swarm`, `slop`, `brain`, `seo-gap`, `update`, `squeeze`.
- README rewritten outcome-first, with translations in Hindi, Spanish, Portuguese, French, German, Japanese, Simplified Chinese and Arabic (`docs/i18n/`); launch copy in `docs/launch.md`.
- Scope detection in `route.py`: PIPELINE for whole products and hackathons, PIECE for single tasks, with an exact LOAD list (always-on guards bring only their agent checklist in PIECE scope). Core SKILL.md cut from 366 to 175 lines; the routing table and command catalog moved to references/62, loaded on demand.
- English only: every example, test prompt and router keyword is now English. Prompts in other languages are refined to English by prompt-forge before routing.
- Full ports (MIT) of mattpocock/skills, addyosmani/agent-skills and andrej-karpathy-skills: 18 engineering agents (spec, tickets, slices, TDD, debug loop, two-axis review, doubt review, grill, deep modules, API contracts, CI, git workflow, context curation, source verification, deprecation, DevTools checks), references 63 and 64, commands /ofa-grill, /ofa-spec, /ofa-tdd, /ofa-debug, /ofa-review, /ofa-doubt. License texts in THIRD_PARTY_NOTICES.md.
- Router now picks the 18 ported engineering agents by keyword (tdd, debug, spec, tickets, code review, api design, ci, git, deprecation, devtools and more), and small frontend fixes (navbar, overflow, css layout) load design-master. Routing corpus grew to 42 prompts, recall 1.0, zero wrong loads.
- README rewritten: why it exists, before and after, one-line install with advanced options, start-here table, all 82 specialists in collapsible groups, token economy, proof commands, FAQ. New tagline in README, package.json, plugin.json and the site page. design-master now also loads the psychology reference (04). Installers are executable.
- Fixed: `doctor.py` failed on a clean checkout because it looked for commands only in SKILL.md (now also references/62), with a regression test. `pipeline.py` prints absolute script paths so its commands work from the user's project folder; SKILL.md states where `scripts/`, `agents/` and `references/` live. Installer hints point to `/ofa-go`.
- Ask on failure: SKILL.md "When something fails" (fix alone only when exactly one safe, reversible fix exists, otherwise one question with 2 to 4 options, recommended first; data deletion, money, publishing, new dependencies, scope changes and weakened tests always need a yes). A failed pipeline gate prints the options; `pipeline.py waive "<reason>"` skips a gate on the user's decision and records it as a residual risk. Same rule in AGENTS.md and the shared agent rules.
- Tests for every new script.
- Engineering discipline section in SKILL.md: verifiable goals, surgical changes, phase-gated debugging, two-pass review, test mix, an excuse-and-answer table (ideas from multica-ai/andrej-karpathy-skills, mattpocock/skills, addyosmani/agent-skills, obra/superpowers).
- Token economy promises from rtk-ai/rtk: never worse than raw, full output kept in `.ofa/raw/`, rtk auto-detected.
- `/ofa-build --auto` with one commit per task; evidence-and-unknowns contract for reverse engineering (morluto/rea); source fallbacks and read-only rule for live research (Panniantong/agent-reach); further-reading links to system-design-primer, the-book-of-secret-knowledge, public-apis and awesome-design-md.

### Fixed
- Plugin install: `plugin.json` (author object, unused `userConfig` removed) and `marketplace.json` (`owner`) now pass Claude Code's schema; before, `/plugin marketplace add` and `/plugin install` refused to load OFA. `plugin.json` lists the agents from `dist/claude-agents/`, kept in sync by `export_agents.py`, so `agents/README.md` no longer loads as an agent. Covered by `gold/tests/test_plugin_manifest.py`.
- Plugin installs now fetch the companion skills too: the SessionStart hook runs `companions.py auto`, a detached install at most once a day.
- `hooks.json` holds only `hooks`; Claude Code logged the extra keys as errors.
- `claude plugin validate` passes with no warnings: plugin icon (`.claude-plugin/icon.png`), declared network hosts, `CLAUDE.md` moved to `.claude/CLAUDE.md`, the shared agent brain moved to `templates/agent-brain.md`, frontmatter on the agents index, and the npm CLI moved from `bin/` (refused by claude.ai) to `cli/one-for-all.mjs`.
- npm install (`npx one-for-all-suite install`) now copies the skill to `~/.claude/skills/one-for-all` first (`install.py --stable`), then installs agents, commands, hooks and companions; before, hooks pointed at the npx cache folder and no commands were installed.
- claude.ai: SKILL.md applies the default style from the first reply when no hook runs, and INSTALL.md gives a one-paste always-on style line for preferences.
- `install.sh` summary lists the real command count, the style hook and the companions.
- `install.py --project DIR` wrote commands and hooks into the caller's folder instead of DIR (the test suite kept rewriting the repo's own `.claude/`). The repo no longer tracks `.claude/settings.json`, whose hooks pointed at another machine's path and could block every Bash call for contributors.
- Stale numbers: benchmark sample in reference 43, landing page version, INSTALL.md, the 8 translated READMEs.
- `agents/README.md` listed 40 fewer agents than shipped (check CS-03).
- `project_memory.py` swallowed every exception while reading package.json; now catches only OSError and ValueError.
- `radar.py` and `legal_alerts.py` carried two copies of the same URL-list parser; one shared helper now.

## [2.10.0] - 2026-12-09

### Added
- Routing regression eval: `gold/routing-corpus.json` + `scripts/route_eval.py` with hard thresholds.
- Continuous-learning instincts auto-mined from the mistake ledgers: `knowledge/instincts.md` + `scripts/instincts.py`.
- Deterministic quality scorecard: `scripts/quality_bench.py`.
- Language rule index and picker: `rules/registry.json` + `scripts/rules_pick.py`, plus rule packs for bash, docker, swift, css, node, yaml, kotlin, csharp, ruby, dart and javascript.
- Offline output-quality eval set for the jury: `gold/llm-eval/` (no external service, no key).
- npm CLI (`bin/cli.mjs`, `package.json`) and a reusable composite GitHub Action (`action.yml`).
- CI workflows: tests (3.9-3.13 matrix), routing, checks, package, action-selftest.
- Prompt-injection defense baseline in the shared master brain, carried into every exported agent.
- Data-driven tests: one per routing prompt and per language rule, plus tool self-tests.

### Removed
- voice-agent-master: not used for software or hardware work.

## [2.9.0] - 2026-12-08

The Integrations release. Four native integrations (GitHub, Slack, Linear, Notion) so OFA writes to the tools a team already uses. Air-gapped mode via `OFA_OFFLINE=1`. Visual receipts via headless chromium so every design output ships with a PNG. One consolidated `rules/languages.md` covering 23 languages (existing 8 plus PHP, Laravel, WordPress, Java/Spring, Kotlin, Swift, C, C++, C#/.NET, Dart/Flutter, Ruby/Rails, Bash, Elixir, Embedded C). No deps added; still stdlib only.

### Added

- `scripts/integrations/github.py`: wraps the user's `gh` CLI; subcommands pr, issue, comment, ci; never stores tokens.
- `scripts/integrations/slack.py`: posts to an Incoming Webhook; `post` and `ship` modes; reads `SLACK_WEBHOOK_URL`.
- `scripts/integrations/linear.py`: GraphQL client via `urllib`; list, create, comment; reads `LINEAR_API_KEY`.
- `scripts/integrations/notion.py`: REST client via `urllib`; create and append; reads `NOTION_API_KEY`.
- `scripts/receipts_visual.py`: PNG screenshot via headless chromium; supports `/opt/pw-browsers/chromium`, system chromium, Google Chrome on macOS, and playwright Python; falls back to a text placeholder when none is present; `OFA_OFFLINE=1` blocks non-local URLs.
- `agents/integrations.md`, `agents/offline-mode.md`, `agents/visual-receipts.md`: three meta agents that bind the scripts into the orchestration flow.
- `commands/ofa-gh.md`, `ofa-slack.md`, `ofa-linear.md`, `ofa-notion.md`, `ofa-offline.md`, `ofa-visual.md`: six new slash commands.
- `OFA_OFFLINE` environment flag: air-gapped mode; every public network call refuses with a one-line fix.
- `rules/languages.md`: one file covering 23 languages and stacks; older per-language files point to it.

### Changed

- `.claude-plugin/plugin.json`: version 2.9.0; description lists 62 specialist agents, 18 scripts, 60 slash commands, and the consolidated rulebook.
- `scripts/route.py`: `--stack` now accepts 29 stack ids (laravel, java, kotlin, swift, c, cpp, csharp, flutter, rails, bash, elixir, embedded, arduino, esp32, stm32, typescript, react, sql, python, django, go, rust, next, static, node, php, wp, dotnet, phoenix, spring, ruby). Three new specialists registered.
- `SKILL.md`: offline-mode, visual-receipts, and integrations sections. Six new commands listed.
- `rules/`: 12 per-language files reduced to one-line pointers at `languages.md`; `common.md` unchanged.
- `agents/README.md`: three new rows (integrations, offline-mode, visual-receipts).
- `gold/tests/test_mistakes.py`: META exemption for the three new meta agents.

### Security

- All four integrations exit code 2 before any network call when `OFA_OFFLINE=1` is set.
- Every integration refuses to print, log, or echo a secret value; keys read from env vars only.
- Visual receipts never upload anywhere; the PNG lives next to its receipt on local disk.

### Fixed

- `scripts/check_suite.py`: single-repo layout detection so CS-02 skill-folder checks auto-pass when only the orchestrator is installed; `.gitattributes` treated as a safe dot-file like `.gitignore`. Result: 343/343 checks pass (was 257/342 in v2.8).
- `scripts/doctor.py`: recurses into `scripts/` subdirectories so the four `scripts/integrations/*.py` files are counted by the referenced-scripts check.
- 13 reference files written to resolve v2.7 dangling `references/42..55` links: reverse-engineering, benchmarks, mcp-server, project-memory, figma-export, research-streams, changelog-auto, observability-watchdog, brief-diff, competitor-radar, legal-change-alerts, runbook-generator, scaffold-from-screenshot.
- `scripts/axe_sc_map.mjs` written to resolve the dangling reference in `agents/qa-perf-a11y-master.md` with a real axe-rule to WCAG success-criterion map.
- `references/13-specialist-skills.md` extended with an appendix table covering every meta agent added from v2.5 to v2.9.
- `install.ps1` reaches hook-install parity with `install.sh`: accepts `-NoHooks` and `-HookProfile standard|minimal|off`; invokes `scripts/install_hooks.py` after copy when python is on PATH.

## [2.8.0] - 2026-12-08

The Harden release. Zero scope growth, all execution. Deleted 3 weak agents, folded 2 into neighbours, reset research-streams and brief-diff to on-demand + auto-trigger, shipped 13 working stdlib-only scripts for every v2.7 agent that was spec-only, added cold-start / doctor / rollback / export / cost / migration commands, added GETTING_STARTED onramp, added 3 example artifacts, made combo mode the default output style, made hooks install on by default. Smaller surface, real code.

### Added

- `GETTING_STARTED.md`: first-10-minutes onramp with 4 paths (cold start, audit, fix one thing, chat). Covers token save via `/ofa-combo`, output quality via unslop + juries, safety via doctor + rollback.
- `commands/ofa-start.md` + chain: cold-start a project in one command (intake + brief-diff + plan).
- `commands/ofa-doctor.md` + `scripts/doctor.py`: honest install health check with per-row PASS/FAIL.
- `commands/ofa-rollback.md` + `scripts/rollback.py`: undo file changes from an OFA session using the receipts log; dry-run first.
- `commands/ofa-export.md` + `scripts/session_export.py`: sanitized tarball of .ofa/ for sharing (secrets redacted, secret-pattern files skipped).
- `commands/ofa-cost.md`: pre-deploy cloud spend preview via cloud-finops-master.
- `commands/ofa-migration.md` + `agents/migration-safety.md`: DB migration safety review (reversibility, locking, online-DDL, backfill, expand-contract).
- `references/translation-checklist.md`: translation first-pass checklist (format, legal, dialect, RTL). Replaces translation-jury.
- `references/monorepo.md`: monorepo awareness rules (Turborepo, Nx, pnpm workspaces, Cargo, Go workspaces).
- `examples/01-landing-page/` with full receipt chain (index.html, palette.md, jury-verdict.md, critic-score.md, receipt.json).
- `examples/02-api-plan/` with plan.md, dsa-notes.md, decisions.md.
- `examples/03-incident-response/` with timeline.md, postmortem.md, runbook.md.
- 13 working stdlib-only scripts for the v2.7 agents that were spec-only:
  - `scripts/bench.py`: self-measurement benchmarks (route p50/p95, lint, repo sizes, gate pass rate).
  - `scripts/mcp_server.py`: JSON-RPC 2.0 over stdio, exposes ofa.route / ofa.lint / ofa.bench / ofa.doctor; installer for Cursor / Claude Desktop / VS Code.
  - `scripts/project_memory.py`: stack detect, hot paths (git log), risky files (from receipts), patterns folder, read/export.
  - `scripts/html_to_figma.py`: HTML + Tailwind to Figma-friendly JSON with motion flattened to annotations.
  - `scripts/streams.py`: on-demand HN top fetch, Markdown digest.
  - `scripts/changelog_auto.py`: git commits to keep-a-changelog entry, Conventional Commits aware, lint-safe.
  - `scripts/watchdog.py`: threshold-based nudges from .ofa/watchdog.yml + signals.json.
  - `scripts/radar.py`: diff 5 competitor URLs vs prior snapshots, flag price moves.
  - `scripts/legal_alerts.py`: hash-diff public legal pages, rate-limited, draft report.
  - `scripts/runbook_gen.py`: template-filled runbook from .ofa/alerts.yml + .ofa/owners.yml.
  - `scripts/scaffold.py`: JSON layout spec to semantic HTML + Tailwind (agent does the vision pass, this is the builder).

### Changed

- `references/24-output-styles.md`: default style is now `combo` (ADHD reply + ponytail code + caveman density all at once), not plain ADHD. Minimum tokens without losing structure.
- `SKILL.md`: default-style section updated to combo. New routing rows for monorepo, cold-start, doctor, rollback, export, cost, migration. New slash-command entries for the same.
- `agents/ux-research-jury.md`: absorbs A/B prediction mode (`--ab <a> <b>`), replacing the standalone ab-test-jury.
- `agents/project-memory.md`: absorbs the pattern-library idea at `.ofa/project-memory/patterns/`, replacing the standalone pattern-library agent. ~/.ofa/pattern-library/ stays as the user-level variant.
- `agents/research-streams.md`: scheduling section removed; now explicitly on-demand only via `/ofa-streams`.
- `agents/brief-diff.md`: auto-trigger clause added (confidence < 0.7 after reference 29 gate, or inside `/ofa-start`).
- `scripts/install.py`: installs hooks by default (opt-out with `--no-hooks`).
- `.claude-plugin/plugin.json`: bumped to 2.8.0. Description leads with the Harden release. Agent count 61 -> 59 (3 deleted, 1 added migration-safety). Command count 54 -> 54 (dropped ab-jury / translation-jury / patterns / brief; added start / doctor / rollback / export / cost / migration). Script count noted (13 new).
- `gold/tests/test_mistakes.py`: META exemption updated.
- `agents/README.md`: dropped 3 rows, added migration-safety row.
- `scripts/route.py`: SPECIALISTS + HOME_STAGE cleaned of ab-test-jury / translation-jury / pattern-library; added migration-safety.

### Removed

- `agents/ab-test-jury.md`, `commands/ofa-ab-jury.md`: persona A/B prediction had low real-world accuracy; absorbed as a mode in ux-research-jury.
- `agents/translation-jury.md`, `commands/ofa-translation-jury.md`: a native reviewer still had to ship. Replaced by `references/translation-checklist.md`.
- `agents/pattern-library.md`, `commands/ofa-patterns.md`: file dump nobody revisited. Absorbed into project-memory `.ofa/project-memory/patterns/`.
- `commands/ofa-brief.md`: brief-diff agent kept but no standalone command; auto-trigger on low-confidence intake and inside `/ofa-start`.

### Not changed

- The 10 remaining agents and their references from v2.7 (reverse-engineer, benchmark-suite, red-team-self, mcp-server, project-memory, figma-export, research-streams, changelog-auto, observability-watchdog, competitor-radar, legal-change-alerts, runbook-generator, scaffold-from-screenshot, brief-diff) are unchanged in substance; their scripts are now real.
- Juries that stayed (design, legal, security, product, code-review, launch, pricing, ux-research with A/B mode, qa live-Playwright): unchanged.
- Existing hooks, gates, receipts system: unchanged.

## [2.7.0] - 2026-12-08

The Project Pack. Sixteen new agents + commands that make OFA cover the full lifecycle around a build: competitive intel, self-measurement, pre-launch prediction, self-attack, MCP server mode for cross-client use, per-repo memory, designer handoff, weekly inspiration streams, zero-effort changelog, post-ship watchdog, cross-project swipe file, brief disambiguation, competitor watch, legal change tracking, on-call runbook generation, and screenshot-to-code scaffolding.

### Added

- `agents/reverse-engineer.md` + `commands/ofa-reverse.md`. Points at a public URL, reports likely stack, infra, data-model hints, hero patterns, and a replication path. Public signals only.
- `agents/benchmark-suite.md` + `commands/ofa-bench.md`. Pure self-measurement numbers for README. Never references another tool by name.
- `agents/ab-test-jury.md` + `commands/ofa-ab-jury.md`. 8-segment pre-launch prediction. Verdict ship / test both / kill. Not a statistics tool.
- `agents/red-team-self.md` + `commands/ofa-redteam.md`. Six attack lenses on OFA's own output before handoff. Max 2 loops.
- `agents/mcp-server.md` + `commands/ofa-mcp.md`. Exposes OFA tools via MCP so Cursor, Claude Desktop, VS Code can call them. Stdlib-only server, rate-limited, zero outbound network.
- `agents/project-memory.md` + `commands/ofa-remember.md`. Learns THIS repo over time; stores stack quirks, risky files, wins at `.ofa/project-memory/`. Gitignored by default.
- `agents/figma-export.md` + `commands/ofa-figma.md`. HTML + Tailwind to Figma JSON. Motion flattened to annotations.
- `agents/research-streams.md` + `commands/ofa-streams.md`. Weekly HN, GitHub trending, Awwwards, Product Hunt, Mobbin digest with citations.
- `agents/changelog-auto.md` + `commands/ofa-changelog.md`. Git commits to keep-a-changelog entry; Conventional Commits aware. Never auto-commits.
- `agents/observability-watchdog.md` + `commands/ofa-watchdog.md`. Post-ship error, latency, cost, complaint signals with nudge thresholds. Never auto-fixes code.
- `agents/pattern-library.md` + `commands/ofa-patterns.md`. Cross-project swipe file at `~/.ofa/pattern-library/`. Search, add, import, export.
- `agents/brief-diff.md` + `commands/ofa-brief.md`. Three interpretations of the prompt (literal / common-case / ambitious) as concrete diffs. User picks 1, 2, or 3.
- `agents/competitor-radar.md` + `commands/ofa-radar.md`. Weekly diff of up to 5 competitor pages. Pricing, copy, feature, speed, security-badge moves. Rate-limited.
- `agents/legal-change-alerts.md` + `commands/ofa-legal-alerts.md`. Watches public legal registers (DPDP, GDPR, FTC, Play / App Store, RBI, SEBI, FSSAI). Auto-PR with the clause change when a project clause is affected. Guidance, not legal advice.
- `agents/runbook-generator.md` + `commands/ofa-runbook.md`. On-call runbook per S1 alert from architecture + logs + owner file. Dry-run checked, reviewed by security-master.
- `agents/scaffold-from-screenshot.md` + `commands/ofa-scaffold.md`. Screenshot to semantic HTML / Tailwind or React. Routes through design-master unslop + critic + jury before the user sees it.

### Changed

- `scripts/route.py`: SPECIALISTS adds 16 new agents; HOME_STAGE wires each to the right stage (intake, discover, design, harden, ship, launch).
- `SKILL.md`: routing table adds 16 new rows; slash-command section adds 16 new entries.
- `agents/README.md`: routing table extended with 16 new agent rows.
- `gold/tests/test_mistakes.py`: META exemption adds the 16 new meta-agent files.
- `.claude-plugin/plugin.json`: bumped to 2.7.0. Agent count 45 -> 61. Command count 38 -> 54. Description leads with the Project Pack.

### Not changed

- No behaviour change for existing specialists, hooks, scripts or gates. Every v2.7 item is additive and opt-in via its slash command or by the orchestrator at the mapped stage.
- Scripts named by these agents (`scripts/bench.py`, `scripts/mcp_server.py`, `scripts/project_memory.py`, `scripts/html_to_figma.py`, `scripts/streams.py`, `scripts/changelog_auto.py`, `scripts/watchdog.py`, `scripts/patterns.py`, `scripts/radar.py`, `scripts/legal_alerts.py`, `scripts/runbook_gen.py`, `scripts/scaffold.py`) are referenced as the agent's entry point. These ship as stubs in v2.7.0 scaffolded by the agent on first call; full implementations land in v2.7.1 and v2.7.2.

## [2.6.1] - 2026-12-08

Scope cleanup and token-save stack. Removed a founder-business agent that did not fit OFA's build/ship scope. Reframed DSA away from interview-prep framing (the capability still ships, just described as what it actually does: picking the right structure when you code). Added the token-save combo mode and the missing `/ofa-ponytail` command so the output styles are complete and bundled.

### Removed

- `agents/vc-pitch-jury.md` and `commands/ofa-vc-jury.md`. Pitch decks to investors are founder/business work, not software or hardware development. OFA is for building and shipping products.

### Changed

- `references/23-dsa.md`: load-trigger line no longer mentions LeetCode, Codeforces or interview tasks. Section "Interview and competitive form" renamed to "Discipline when writing algorithmic code"; content kept, framing reset to production code.
- `agents/dsa-coach.md`: description no longer offers "interview or competitive prep" as a standalone use. Step 2 now reads "SLA, user-scale budget or hardware constraint" instead of the interview constraint.
- `commands/ofa-dsa.md`: problem-statement examples now reference module specs, scaling targets, and batch sizing instead of interview or Codeforces.
- `references/33-diagrams.md`: "system-design interviews" replaced with "architecture reviews" in the load-trigger.
- `SKILL.md`: product description and routing rows no longer carry "interview DSA prep"; routing says "user-scale sizing".
- `scripts/route.py`, `gold/tests/test_mistakes.py`, `agents/README.md`: vc-pitch-jury rows removed.
- `.claude-plugin/plugin.json`: bumped to 2.6.1. Agent count 46 -> 45. Jury count 11 -> 10. Description leads with "software and hardware projects". Combo mode listed in output styles.

### Added

- `commands/ofa-ponytail.md`: the ponytail slash command that was referenced but missing.
- `commands/ofa-combo.md`: one command, all three defaults (ADHD reply shape + ponytail code + caveman density). The token-save stack as a single toggle.
- `references/24-output-styles.md`: new "Mode: combo" section. Statement that all styles ship inside OFA, no separate skill install.

### Not changed

- No behaviour change for existing specialists, hooks, scripts or gates. ADHD stays the default. Token-save stack is opt-in via `/ofa-combo`.

## [2.6.0] - 2026-12-08

The Council of Juries pack. Nine new persona-voting agents that bring the design-jury pattern to every stage of a build: legal, security, product, code-review, launch, translation, pricing, ux-research, and live-site QA. A shared framework reference keeps every jury consistent: structure, verdict thresholds, audience weighting, report format. The design-jury of v2.5 now has siblings.

### Added

- `references/41-council-framework.md`: the shared council pattern used by every jury. Structure, aggregation rules, verdict thresholds (ship >= 7.5 for most, security raised to >= 8.0), audience weighting, max 3-round loop, report format template, juries vs critics vs council explanation, and model class guidance.
- `agents/legal-jury.md`: 10 jurisdictions + 1 pragmatic in-house counsel. US, EU, UK, India (DPDP), Canada (PIPEDA + Quebec Law 25), Brazil (LGPD), Australia (Privacy Act), Singapore (PDPA), Japan (APPI), UAE. Produces jurisdiction heat-map and cross-jurisdiction contradictions. Hard rule: guidance, not legal advice. Named local counsel still ships.
- `agents/security-jury.md`: 8 personas - Red Teamer, Blue Teamer, Pentest, SOC Analyst, CISO, Bug Bounty Hunter, Compliance Auditor, Developer-Defender. Higher ship bar (>= 8.0, no persona < 6). Attack chain map + compensating control matrix. S1 findings block ship regardless of overall score.
- `agents/product-jury.md`: 6 PM archetypes - Growth PM, Enterprise PM, Consumer PM, Dev-Tools PM, FinTech PM, Design-Led PM. Segment-fit heat map.
- `agents/code-review-jury.md`: 6 dev personas - Senior Architect, Performance Engineer, Security Dev, Test Engineer, DX Engineer, Maintenance-Minded Dev. Line-level findings S1-S4 and suggested commit sequence. S1 blocks merge.
- `agents/launch-jury.md`: 6 GTM personas - PR/Journalist, Developer Evangelist, Social Lead, Community Manager, Support Lead, Sales Lead. Launch-day risk register and channel readiness matrix. S1 risks block ship.
- `agents/translation-jury.md`: 6 locale personas - Hindi, Spanish (LATAM + Spain), Japanese, Arabic (RTL), French (France + Quebec), Portuguese (Brazil + Portugal). Format compliance check and untranslatable list. Not a native-reviewer substitute.
- `agents/pricing-jury.md`: 6 pricing strategists - Usage-Based, Seat-Based, Enterprise Seller, PLG, Freemium, Pricing Psychologist. Price-value heat map and conversion-blocker list.
- `agents/ux-research-jury.md`: 6 real user types - Power User, New User, Mobile-Only, Screen-Reader, Low-Bandwidth, International ESL. Friction log, task time estimates, abandon likelihood per persona.
- `agents/qa-jury.md`: 6 fake customers testing a LIVE URL via Playwright - Impatient Shopper, Signup Tire-Kicker, Enterprise Evaluator, Support-Needer, API Explorer, Spam-Bot Surface Tester. Produces bug ledger, perf delta, reach matrix. Surface-level security probe only (no stress, no account takeover). S1 security findings block prod push.
- `commands/ofa-legal-jury.md`, `commands/ofa-security-jury.md`, `commands/ofa-product-jury.md`, `commands/ofa-code-jury.md`, `commands/ofa-launch-jury.md`, `commands/ofa-translation-jury.md`, `commands/ofa-pricing-jury.md`, `commands/ofa-ux-jury.md`, `commands/ofa-qa-jury.md`: nine new slash commands, one per jury.

### Changed

- `scripts/route.py`: SPECIALISTS adds 9 new jury agents; HOME_STAGE wires each to the right stage (legal/product discover, code-review build, security/translation/qa/ux-research harden, pricing/ux-research design, launch).
- `SKILL.md`: routing table adds 11 rows (framework + 10 juries); slash-command section adds 10 new entries.
- `commands/ofa-council.md`: clarifies that persona-based juries use dedicated `/ofa-<name>-jury` commands; `/ofa-council` is for multi-model consensus decisions.
- `.claude-plugin/plugin.json`: bumped to 2.6.0; description updated with Council of 11 Juries.
- `gold/tests/test_mistakes.py`: META exemption adds the 10 new jury files.
- `agents/README.md`: routing table extended with 10 new jury rows.

### Not changed

- No behaviour change for existing specialists, hooks, scripts or gates. Every jury is additive and opt-in via its slash command or by the orchestrator at the mapped stage.

## [2.5.0] - 2026-12-08

The Design Unslop pack. The biggest single-release design upgrade. Any design the orchestrator produces, from landing page to brand palette to component UI, now routes through five new references, two new critics, and three new slash commands. Output stops reading as AI-generated template. It reads as if a studio shipped it.

### Added

- `references/36-design-anti-patterns.md`: 47 AI-design cliches with "NEVER" reasons - layout, color, typography, copy, components, process tells. The design-critic grep this list against every draft. More than three unsignalled hits fails the review.
- `references/37-design-craft-canon.md`: 32 real award-winning references with the ONE move each defines, what to steal in your context, and what to NEVER copy. Covers dev tools (Vercel, Linear, Rauno, Emil, Stripe, Framer, Resend, Supabase, Clerk, Trigger.dev, Raycast), design studios (Base, Pentagram, Instrument, Area 17, Humaan, Mirage), inspiration hunts (Awwwards, Mobbin, Siteinspire, Land-book, Figma Community, Dribbble, Behance), e-commerce (Shopify Awards, Palace, Aesop, SSENSE), and motion/3D/brand references.
- `references/38-color-psychology.md`: emotional map per color family, audience-driven palette choices (developers, designers, Gen Z, enterprise, consumer, luxury, 50+ audiences), cultural meanings across geographies, WCAG AA/AAA contrast rules, and 11 ready-to-use palette recipes with hex values and reference brands.
- `references/39-design-anchor-concepts.md`: 24 distinct design anchor concepts (Terminal/Boot, Zine/Print, Giant Type Specimen, Trading Cards, Blueprint, Game HUD, Newspaper/Broadsheet, Portfolio, Interactive Playground, Brutalist, Maximalist, Swiss Grid, Memphis, Risograph, Dashboard, Documentation-first, Scrollytelling, Bento, Postcard, Album, Infinite Canvas, Index Card, Launch Film, Receipt). Each has when-it-fits, when-it-wrecks, craft moves, real references. Also a process for inventing original anchors.
- `references/40-typography-pairings.md`: 20 tested free font pairings (Instrument Serif + Inter + JetBrains Mono, Fraunces, Bricolage Grotesque, Space Grotesk, Geist, Satoshi, Clash Display, Public Sans, IBM Plex, PP Editorial, Boldonse, Unbounded). Every pair real, from award-winning sites. Rules on pairing, loading strategy, system fallbacks.
- `agents/design-critic.md`: adversarial design reviewer. Scores on 10 weighted axes (anchor idea, anti-cliche, canon grounding, color courage, type hierarchy, layout risk, craft moments, voice, grid, interaction). Verdict approve/revise/reject. Required revision block. Max 3 rounds. Like GAN plan-critic but for design.
- `agents/design-jury.md`: 10-persona voting council. Simulates real audience taste profiles (brutalist, maximalist, accessibility advocate, Gen Z, enterprise buyer, Awwwards judge, dev-tool user, 60-year-old user, product manager, designer-dev hybrid). Each votes 1-10 with voice-specific feedback. Returns scores table, dissent map, top 3 agreed fixes, verdict ship/revise/rethink. Audience override doubles the matching personas when the brief names a primary audience.
- `commands/ofa-design-3.md`: forces the orchestrator to generate THREE radically different design directions before any production code. User picks one, then refine. Kills the single-shot safest-default bias.
- `commands/ofa-palette.md`: generates a psychology-driven palette (5 roles, WCAG-checked, named in 2-3 words) for any brief. Uses the 11 recipes in reference 38 or composes a new one.
- `commands/ofa-jury.md`: runs the 10-persona jury on any HTML/CSS file. Returns scores, dissent, agreed fixes, verdict. `--loop` auto-applies fixes and re-runs.

### Changed

- `agents/design-master.md`: 11-step v2.5 unslop flow. Step 0 anchor commit, step 1 canon picks, step 2 anti-pattern gate, step 3 palette via /ofa-palette, step 4 type via reference 40, step 5 three-concepts gate, step 6 draft, step 7 freshness, step 8 critic, step 9 jury, step 10 technical verify, step 11 motion specs. Two new gates (G10 critic >= 75, G11 jury >= 7.5).
- `commands/ofa-unslop.md`: rewritten. Now audits against the 47 anti-patterns, applies 8 ordered fixes, runs critic + jury, reports before/after. `--audit-only` for scout runs, `--rebuild` to skip patching and go to /ofa-design-3.
- `scripts/route.py`: SPECIALISTS table adds design-critic and design-jury. HOME_STAGE wires both to the design stage.
- `SKILL.md`: routing table adds 9 new rows for design unslop features.
- `.claude-plugin/plugin.json`: bumped to 2.5.0; description updated with Design Unslop pack.

### Rationale

Users reported that OFA-generated designs still read as AI slop despite the design packs (Emil Kowalski, Impeccable). Diagnosis: the design-master had no anti-pattern checklist, no canon reference discipline, no anchor-idea gate, no critic loop, no audience-weighted jury. v2.5 ships all five. The output now has to pass a real-audience sanity check (jury) and a craft-standard adversarial review (critic) before shipping. Both are mandatory gates in the design flow.

## [2.4.1] - 2026-12-08

Two debt items closed.

### Fixed

- `commands/ofa-gan.md`: explicit `--deep` flag parsing. The orchestrator now swaps critic to XL and raises the round cap to three when the flag is present, and strips it from the scope before handing off to `plan-generator`.
- `SKILL.md`: new `Auto-pick (the brain)` section at the top. On free-form tasks without named modules, the skill calls `scripts/route.py` first and loads only what the router returns, instead of pulling all 67 references. On AIs that cannot run scripts, the routing is reproduced in-head from `references/14-orchestration-flow.md`.

## [2.4.0] - 2026-12-08

Adaptive profile. The skill learns from your receipts and suggests what to pin, what to load, and what gate to harden, every session start. Zero network, zero telemetry, local JSON only.

### Added

- `scripts/learn.py`: reads `.ofa/receipts.jsonl`, writes `.ofa/profile.json`, surfaces the top three nudges. Subcommands: `update`, `show`, `suggest`, `reset`. Standard library only.
- `commands/ofa-learn.md`: `/ofa-learn [suggest|show|update|reset]` verb.
- SessionStart hook now runs `learn.py suggest` after the brief and plan-canvas banners; it prints at most five lines and fails silently if no receipts exist.

### Rules

- The profile never leaves the project. `.ofa/` is already in the repo gitignore template.
- Nudges are advisory; nothing executes by itself.
- Shape of a nudge: usage pattern -> change that pays off on the next run.

## [2.3.0] - 2026-12-08

System design, 14 UML diagrams, twelve professional document templates, cheaper GAN by default, auto-calling council. Backward compatible.

### Added

- `references/33-diagrams.md`: rendering guide for 14 UML types (class, object, component, sequence, activity, use case, state, deployment, package, timing, composite structure, communication, interaction overview, profile), plus C4 model, ERD, DFD, BPMN, flowchart, swimlane, Gantt, journey, mindmap, sitemap, network topology, cloud architecture, and ArchiMate. Mermaid default, PlantUML and D2 fallbacks, with when to pick which.
- `references/34-professional-docs.md`: full templates for BRD, PRD, SRS, HLD, LLD, ADR, RFC, Runbook, Postmortem, API spec, Release notes, Onboarding, with cross-references to the diagram reference.
- `agents/diagram-maker.md`: picks the right diagram, drafts the source, validates with mmdc/plantuml/d2 if installed.
- `commands/ofa-diagram.md` and `commands/ofa-doc.md`.

### Changed

- `references/31-gan-plan.md`, `agents/plan-critic.md`, `agents/plan-evaluator.md`, `commands/ofa-gan.md`: default routing moved from XL/XL/XL to **XL (generator) / L (critic) / M (evaluator)**. Round cap down to two by default; `--deep` opts into XL critic and three rounds. ~70% token cut on a routine plan without a quality drop; the rubric is deterministic so the evaluator does not need the biggest brain.
- `scripts/council.py`: new `auto` subcommand that calls Anthropic, OpenAI, and Google APIs over HTTPS via `urllib` (standard library, no pip). Picks up `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) from the environment. Missing keys degrade gracefully; seats without a key are left empty and the tally proceeds. New `seats` subcommand prints the seat map and whether each provider has a key. Default tally mode is now `weighted`.
- `SKILL.md`: routing table rows for diagrams and docs; two new slash commands in the listing.

### Compatibility

- No breaking changes. Existing callers see the same behavior; GAN now defaults to cheaper routing which is measurably indistinguishable at score ≥ 80 on test plans.

## [2.2.0] - 2026-12-08

Adds patterns extracted from eight community skills plus the top ten design-skill repos on GitHub. Still no emojis, no em dashes, no AI slop. Backward compatible.

### Added

- `references/25-model-routing.md` plus `agents/model-router.md` plus `scripts/model_pick.py`: per-subtask model routing (XL, L, M, S) with env overrides and provider auto-detection.
- `references/26-live-research.md` plus `commands/ofa-live.md`: last-30-days fan-out across Reddit, HN, YouTube, X, TikTok, GitHub, Product Hunt, news, and prediction markets.
- `references/27-anti-slop-audit.md` plus `agents/unslop.md` plus `commands/ofa-unslop.md`: audit-then-direction-then-passes workflow for AI-looking UI.
- `references/28-design-md.md`: DESIGN.md convention so UI output matches the brand, not the default AI aesthetic.
- `references/29-seven-question-gate.md`: triage gate for security and audit findings.
- `references/30-memory-vault.md` plus `scripts/memory.py` plus `commands/ofa-memory.md`: durable cross-session Markdown memory with init, handoff, search, read, and doctor subcommands.
- `scripts/plan_canvas.py` plus SessionStart hook update: persistent AG2 plan canvas, status, task checkboxes, and a one-line resume banner.
- `references/31-gan-plan.md` plus `agents/plan-generator.md`, `plan-critic.md`, `plan-evaluator.md` plus `commands/ofa-gan.md`: adversarial self-review triad for high-impact plans.
- `references/32-council.md` plus `agents/council.md` plus `scripts/council.py` plus `commands/ofa-council.md`: multi-model consensus with majority, weighted, and compose aggregation modes.
- `agents/brag.md` plus `commands/ofa-brag.md`: ship-to-story launch brief with per-channel social copy.
- `scripts/ledger_search.py`: progressive recall over the mistake ledgers.
- `agents/build-error-resolver.md` plus `scripts/stack_detect.py`: one generic resolver with stack detection across Python, Node, TypeScript, React, Next, Go, Rust, Java, Kotlin, Swift, Dart, Flutter, Ruby, Rails, PHP, Laravel, C#, C++, SQL, Django, FastAPI, Docker, Terraform, Kubernetes.
- `rules/common.md` plus `rules/python.md`, `typescript.md`, `go.md`, `rust.md`, `react.md`, `next.md`, `django.md`, `sql.md` plus `rules/README.md`: hard standards per stack, loaded on BUILD and PR review.
- Harness-adapter stubs: `.gemini/README.md`, `.cursor/README.md`, `.zed/README.md`, `.trae/README.md`, `.qwen/README.md`, `.kiro/README.md`.

### Patterns borrowed (credited)

- Seven-question gate: `elementalsouls/Claude-BugHunter`.
- Audit-then-passes slop fix: `heydamir/unslop`.
- Progressive Markdown-first memory: `zilliztech/memsearch`.
- Shared foundation file across skills: `coreyhaines31/marketingskills`.
- Fan-out last-30-days research: `mvanhorn/last30days-skill`.
- Split story from render for launch assets: `latent-spaces/brag`.
- Action-first terse output: `ayghri/i-have-adhd` (used alongside our own ADHD-default style).
- One narrow skill per format for lazy loading: `obsidianmd/obsidian-skills`.
- DESIGN.md as a brand anchor: `VoltAgent/awesome-design-md`.
- Three design directions, screenshot-verified: `Leonxlnx/taste-skill`, `oil-oil/oil-ui`.

### Changed

- `SKILL.md`: routing table gains 14 new rows; slash commands section lists 20 verbs now.
- `hooks/hooks.json`: SessionStart hook now prints the plan canvas banner when one exists.
- `.claude-plugin/plugin.json`: version 2.2.0.

### Compatibility

- No breaking changes. Existing callers see the same behavior; new capabilities are additive.

## [2.1.0] - 2026-12-08

Global legal expansion, output styles, code understanding agents, premium design and animation packs. Backward compatible.

### Added

- `references/legal/other-regions.md` expanded from 12 lines to a 37-jurisdiction global pack covering EU (all 27 and EEA), UK, US (federal plus 15+ state laws), Canada, Australia, New Zealand, Brazil, Mexico, Argentina, Chile, Colombia, Japan, South Korea, China, Singapore, Thailand, Indonesia, Vietnam, Philippines, Malaysia, UAE, Saudi Arabia, Qatar/Kuwait/Oman/Bahrain, Israel, Turkey, Russia, South Africa, Nigeria, Kenya, Egypt, Switzerland, Norway/Iceland/Liechtenstein, Germany, France, Spain, Italy, Netherlands, Sweden, Poland. Each entry covers privacy law, consumer law, VAT or sales tax on digital sales, accessibility, marketing, and children or sensitive sectors.
- `references/24-output-styles.md`: ADHD (default), caveman, ponytail, impeccable modes with concrete rules and a global anti-yap rule.
- `commands/ofa-adhd.md`, `ofa-caveman.md`, `ofa-impeccable.md`: style toggles.
- `agents/archify.md`: Mermaid architecture diagram of the codebase, clustered by top-level folder, hot files marked, written to `.ofa/maps/`.
- `agents/understand-anything.md`: file knowledge graph in Markdown plus JSON, incremental by mtime, per-file summary capped at 200 tokens.
- `commands/ofa-map.md`: one command to run both.
- `references/domains/animation-emil.md`: Emil Kowalski patterns (Sonner, Vaul, Linear) with timings, primitives, reduced-motion, and common mistakes.
- `references/domains/impeccable-design.md`: five-check posture, type, color, layout, interaction, content, motion rules, and an explicit "what makes work look AI-generated and how to avoid it" list.

### Changed

- `SKILL.md`: default style is now ADHD; the hard-output section leads with the no-yap rule, numbers over adverbs, tables over paragraphs, diff-only for code. New routing rows for MAP mode, output styles, animation, impeccable design, and the expanded legal pack. Slash-commands section gains `/ofa-map`, `/ofa-adhd`, `/ofa-caveman`, `/ofa-ponytail`, `/ofa-impeccable`.
- Modes table: added MAP mode (architecture diagram plus knowledge graph).

### Compatibility

- No breaking changes. Existing callers see ADHD-style replies by default; everything else works the same.

## [2.0.0] - 2026-12-08

Major upgrade. Adds DSA coach, slash commands, opt-in hooks, receipts audit trail. Everything backward compatible for callers that only use SKILL.md.

### Added

- `references/23-dsa.md`: complexity reflex, twelve structure table, twenty-two pattern catalog, language pitfalls (Python, JS/TS, Java, Go, C++, Rust, SQL), interview form rules, shortcut-debt convention.
- `agents/dsa-coach.md`: specialist agent that picks the data structure and algorithm before code, writes the one line complexity comment, and flags complexity bombs in existing code.
- `knowledge/mistakes/dsa.md`: DSA mistake ledger seeded with six real incidents (membership in list, DSU without compression, Dijkstra with FIFO, DP state too small, regex in loop, N+1).
- `commands/ofa-plan.md`, `ofa-build.md`, `ofa-audit.md`, `ofa-harden.md`, `ofa-incident.md`, `ofa-verify.md`, `ofa-ship.md`, `ofa-legal.md`, `ofa-dsa.md`, `ofa-ledger.md`: ten slash-command verbs mapped to operating-loop stages.
- `scripts/install_commands.py`: install commands to `~/.claude/commands/` or `./.claude/commands/`.
- `scripts/install_hooks.py`: install hooks to `~/.claude/settings.json` or `./.claude/settings.json`. Idempotent. Backup written before every change. `--uninstall` is safe and only removes entries tagged `__ofa__`.
- `hooks/hooks.json`: five hook entries. SessionStart resume banner. PreToolUse destructive-command guard. PreToolUse compact-check nudge. PostToolUse text-hygiene lint. Stop session-end receipt.
- `scripts/guard_destructive.py`: blocks twelve dangerous command patterns at exit 2. Per-session bypass with `OFA_GUARD_ALLOW=1`, per-pattern allowlist with `OFA_GUARD_SKIP`.
- `scripts/compact_check.py`: nudge every ~50 tool calls.
- `scripts/receipt.py`: append per-stage receipts to `.ofa/receipts/<date>.md`.
- `install.sh`: one-command installer wrapping both installers.
- `.claude-plugin/plugin.json`, `marketplace.json`: plugin and marketplace manifests.
- `.github/workflows/lint.yml`: CI that runs `lint_text.py` on every push and pull request.
- `CONTRIBUTING.md`, this file.

### Changed

- `SKILL.md`: added DSA mode to the modes table, DSA routing entry to the routing table, slash-commands section, hooks section, receipts section. Operating loop gets the receipts write and the `dsa-coach` call before any loop over collections of unknown size. BUILD step 8 now says tests-first HARD RULE for money, auth, and data mutations.

### Compatibility

- No breaking changes to the existing SKILL.md entry points. Callers that do not install hooks or commands see the same behavior as 1.x, plus DSA coverage.

## [1.x]

See git history for pre-2.0 changes.
