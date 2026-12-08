# 35 - Pair one-for-all with Claude Code /advisor

`/advisor` is a native Claude Code CLI feature (not a skill) that lets a cheap main model run the session and call a stronger advisor model only on hard parts. one-for-all's class-based routing (reference 25) tells you **which** class each task needs; `/advisor` executes the swap at runtime.

Together they cut tokens the most.

## What /advisor does

- Main model = Sonnet (runs the whole session cheaply)
- Advisor model = Opus (called only when): before committing to an approach, when the same error keeps coming back, before calling the task done
- Explore subagent = Haiku (search, read, fetch)

## Setup in five minutes

### 1. Update Claude Code

```
claude update
```

### 2. Start a session with both

```
claude --model sonnet --advisor opus
```

Or inside a running session:

```
/model sonnet
/advisor opus
```

### 3. Make it your default

Add to `~/.claude/settings.json`:

```json
{
  "model": "sonnet",
  "advisorModel": "opus"
}
```

### 4. Haiku for search and reads

Create `~/.claude/agents/explore.md`:

```
---
name: Explore
description: Fast read-only search and reading.
tools: Read, Grep, Glob, WebFetch, WebSearch
model: haiku
---
Search, read and summarize. Never edit files. Report what you found, with file paths.
```

Restart Claude Code. Run `/agents` to confirm Explore shows Haiku.

### 5. Verify

- Type `/advisor` to see which advisor is on
- Watch for `Advising...` then `Reviewed` in the session
- Press `Ctrl+O` to read the advice Opus gave
- `/usage` to see where tokens went
- `/advisor off` to disable

## How it pairs with OFA

| Task class (reference 25) | OFA says | /advisor runtime |
|---|---|---|
| S (search, read, fetch) | Smallest model | Explore subagent runs on Haiku |
| M (deterministic scoring, lint, rubrics) | Haiku or Sonnet | Sonnet main handles this |
| L (code writing, refactoring, review) | Sonnet | Sonnet main handles this |
| XL (plan generation, novel architecture, critical decisions) | Opus | Sonnet asks Opus as advisor |

So an OFA `/ofa-plan` run looks like:
- Sonnet does the clarify gate, research, draft
- When the `plan-generator` XL step hits a hard architectural choice, Sonnet consults Opus
- `plan-evaluator` M rubric scoring stays on Sonnet
- Result: XL quality on the few hard turns, Sonnet cost on the rest

## Price per 1M tokens (Anthropic API list, Dec 2026)

| Model | Input | Output | vs Opus |
|---|---|---|---|
| Opus 5.5 | $4 | $20 | - |
| Sonnet 5.5 | $2 | $10 | 50% less |
| Haiku 5.5 | $0.10 | $0.50 | 97.5% less |

Rough OFA savings when paired with `/advisor`: a plan that would have cost 6xOpus runs now costs 1xOpus advice + 5xSonnet writes + a few Haiku searches. Roughly 60 to 75% cheaper, same output quality.

## When not to pair

- Pro and Max plans: advisor calls still count toward the plan's usage limits. Pair if you hit limits often; skip if your plan has plenty of headroom and session latency matters more.
- Local-only models (Qwen, Llama via Ollama): `/advisor` is Claude-only. Use OFA's class routing directly on your local models instead.
- Any other AI runtime (Codex, Gemini, Cursor, Zed): no `/advisor` equivalent. OFA's class routing is the full answer there.

## Credit

Setup guide pattern from Shashwat Agarwal (`@shashwat___agarwal`). `/advisor` is an Anthropic Claude Code CLI feature.
