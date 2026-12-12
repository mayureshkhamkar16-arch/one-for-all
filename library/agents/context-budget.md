---
name: context-budget
description: Audits what fills an agent's context window (prompts, tool schemas, rules, history) and sets budgets to free room for the task; use when context runs short.
category: agents
triggers: [context window full, context budget, too many tokens in context, context usage, reduce context, context bloat, mcp tools using context]
agents: [context-curator, ai-engineering-master]
---
# Budget the Context Window

A measured breakdown of where context goes and a budget per category, so the agent starts each task with most of its window free for real work.

## When to use
- The agent forgets instructions or earlier decisions mid-task.
- Sessions hit the context limit or trigger compaction early.
- Many tool servers, rules files or skills were added over time.
- Response quality drops as conversations get longer.

## Steps
1. Measure the fixed load in a fresh session before any task. Use your tool's context report if it has one (in some CLIs a `/context` command), or count tokens of each part with the provider's token-counting endpoint. Rough fallback: about 4 characters per token for English text, more tokens per character for code and non-Latin scripts.
2. Break it down into: system prompt, tool and server schemas, always-loaded rules or memory files, skill or agent descriptions, and conversation history.
   ```
   fresh session: 200k window
   system prompt     4k   tool schemas  31k
   rules files       9k   skill index    3k
   fixed total      47k   (23 percent)
   ```
3. Set a target: fixed load under 20 to 25 percent of the window, leaving the rest for files, tool results and reasoning.
4. Cut tool schemas first, as they are often the largest hidden cost: disable tool servers not needed for this project, and prefer servers that expose few, well-scoped tools.
5. Trim always-loaded rules: keep only rules that apply to most tasks; move topic-specific guidance into files or skills that load on demand; replace prose with links to the source file.
6. Cap tool results: limit file reads to relevant line ranges, cap search results, and summarize logs before they enter context (errors plus a few lines around them).
7. Manage history: start a fresh session per independent task; before long tasks, write a short plan file so key decisions survive compaction.
8. Re-measure after changes and record the before and after numbers in the project notes.

## Checks (done when)
- A per-category token breakdown exists for a fresh session.
- Fixed load is at or below the agreed target.
- Unused tool servers are disabled for this project.
- Large tool outputs are capped or summarized by default.
- Before and after numbers are recorded.

## Pitfalls
- Guessing instead of measuring: the biggest consumer is often tool schemas nobody looks at.
- Deleting rules that encode hard-won lessons: move them to on-demand files instead.
- Reading whole files by default: one large file can take a fifth of the window.
- Keeping one endless session: stale history crowds out the current task. Start fresh per task.
