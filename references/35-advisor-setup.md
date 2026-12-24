# 35 - Model routing in Claude Code (the /advisor change)

## Status (checked 2026-12-24 on code.claude.com/docs/en/advisor)
- Claude Code's `/advisor` (a cheaper main model that consults a stronger one) is **deprecated**.
- It turns off on 2027-01-05 for subscriptions and Console accounts.
- It turns off on 2027-01-20 for Enterprise organizations billed through AWS Marketplace, and for Claude Platform on AWS or Google Cloud.
- The vendor's advice is to run one strong model, picked with `/model`.
- On the Anthropic API, Claude Platform on AWS or Google Cloud, `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` (Claude Code v2.1.353 or later) keeps it on. Treat that as a bridge, not a plan.
- If your settings still hold `"advisorModel"`, remove it.

## What one-for-all does instead
The goal is unchanged: big brain for hard calls, small model for small work, fewer tokens. It is now reached with features that are not deprecated.

| Task class (reference 25) | Where it runs in Claude Code |
|---|---|
| XL (plan, architecture, security, legal) | the main session on one strong model (`/model`); high-stakes calls also go to the `council` agent |
| L (code, review, tests) | the main session, or a subagent with `model: inherit` |
| M and S (search, read, map, receipts, benchmarks) | subagents pinned to `model: haiku`: `archify`, `understand-anything`, `visual-receipts`, `benchmark-suite`, `skill-finder` |

How it is set:
- Subagent `model` takes `sonnet`, `opus`, `haiku`, `fable`, a full model id, or `inherit`.
- Order of precedence: a model named in the call, then the agent's `model` field, then `CLAUDE_CODE_SUBAGENT_MODEL`, then the parent's model.
- To change one agent, edit `model:` in `agents/<id>.md` and run `python3 scripts/export_agents.py`.
- The docs also name `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` (v2.1.257 or later); check that page for its exact effect before relying on it.

## Other tools
- Codex: set a default subagent model in the `[agents]` section of `config.toml`.
- Gemini CLI: give each subagent its own `model`.
- Everywhere else: run one model and let reference 25's classes decide how much context each step gets.
- Delegation rules (when to spawn, worktrees, retries, compaction): reference 14, OF-11.
