# 67: Development workflow map (plan, isolate, execute, review, audit, finish)

Loaded on demand. Shows where each step of a disciplined build lives in OFA, so no step has two owners. Ideas studied from obra/superpowers (MIT), adewale/audit-skill (MIT) and mattpocock/skills (MIT), re-expressed here in OFA's own structure; see THIRD_PARTY_NOTICES.md.

## Order inside the pipeline

BRAIN, then GRILL (gate: `grill-me`, decision log in `docs/decisions/`), then AG2 plan (tasks with exact paths and one verification command each), then an isolated worktree, then task-by-task execution with two reviews per task, then the branch audit, then the G6 sub-gates and the other release gates, then finish the branch.

## Mapping

| Upstream practice | OFA stage | OFA agent or command | Status |
|---|---|---|---|
| brainstorming (superpowers) | intake, BRAIN and GRILL | `project-brain`, `grill-me` (modes, references/16, 17) | existing, extended in 3.7 (modes, repo evidence, exit gate, decision log) |
| grill-me (mattpocock/skills) | GRILL (AG1) | `grill-me`, `/ofa-grill` | existing, extended in 3.7 |
| writing-plans | AG2 plan | `plan-generator`, `plan-critic`, `/ofa-plan` | existing; 3.7 adds exact file paths, decision ids and one verification command per task |
| using-git-worktrees | before build | `git-workflow` (Branches and worktrees) | existing; 3.7 adds the isolation check, ignored-folder check and baseline test run |
| subagent-driven-development | build | `spec-runner` (orchestrator and implementer roles), `/ofa-spec` | existing; 3.7 adds a spec-compliance review then a code-quality review after every task |
| executing-plans | build | `slice-builder`, `spec-runner` | existing |
| test-driven-development | build | `tdd-loop`, `/ofa-tdd` | existing |
| systematic-debugging | build, on failure | `debug-loop`, `/ofa-debug` | existing |
| requesting-code-review | harden | `two-pass-review`, `code-review-jury`, `/ofa-review` | existing |
| verification-before-completion | verify | SKILL.md step 9, release gates | existing |
| branch audit, 8 categories, Clean/Minor/Blocking (audit-skill) | before push, release gate | `audit`, `/ofa-audit`, `scripts/audit_branch.py` | new in 3.7 |
| project-wide deep dives with sub-agents (audit-skill) | harden | `audit` Level 2, `/ofa-audit deep` | new in 3.7 |
| finishing-a-development-branch | ship | `git-workflow` (Finish a branch), `/ofa-finish` | new in 3.7 |

## Rules that hold across the map

- One owner per step: extend the agent named above; never add a second agent for the same step.
- A task is done only when its verification command passes and both reviews pass.
- No push without a branch audit verdict of Clean or Minor; no release with any Blocking finding.
- Destructive finish choices (discard, force) need the user to type the branch name.
