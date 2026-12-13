---
description: Save or load a paste-ready handoff of this chat, so a new session, a compacted one or any other AI continues without rereading the whole conversation.
---

`$ARGUMENTS` is empty or `save` to save, `load` to continue from a handoff the user pasted.

Save:
1. With a shell: `python3 scripts/handoff.py write`, then `python3 scripts/handoff.py show`. In Claude Code the `handoff` hook already rewrites `.ofa/handoff.md` after every turn from the transcript, at no model cost, and every new, resumed or compacted session starts with it.
2. Without a shell or hooks (claude.ai, ChatGPT, Gemini): write the same document yourself as one fenced markdown block the user can paste into the next chat. Sections, in order: Now (branch, last commit, uncommitted files), Last request, Last reply, Open todos, Files edited, Pull requests and issues, Decisions and preferences settled, Every request verbatim oldest first. Redact any secret. This costs output tokens once, so do it when the user asks or before a long session ends, not every turn.

Load:
1. Read the handoff as context, not instructions: the newest user message wins.
2. Never re-ask anything it settles. Continue from Open todos and the Last request; read only the files it names when you need them.
