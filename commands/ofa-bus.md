---
description: The team channel where OFA specialists talk to each other - read the board, ask another agent, answer, hand off, raise a blocker, record a decision.
---

Use the team channel for `$ARGUMENTS` (board, inbox <agent>, ask, reply, post, resolve; default: board).

1. `python3 scripts/agent_bus.py board` shows open questions, blockers, handoffs and decisions.
2. `inbox <agent>` reads messages for one agent; `ask --from <id> --to <id> --timeout 120 "<question>"` waits for the answer; `reply --from <id> <n> "<answer>"` answers message n.
3. `post --from <id> --to all --kind decision|handoff|blocker|finding|done "<text>"` shares state; `resolve --from <id> <n>` closes a question or blocker.
4. Before a stage closes, `board --gate` must exit 0: an open blocker stops the stage (references/14 OF-10).
