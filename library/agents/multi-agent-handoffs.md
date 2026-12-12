---
name: multi-agent-handoffs
description: Defines structured handoff documents between agents or sessions so the receiver has goal, state, evidence and next step; use when work passes between agents.
category: agents
triggers: [agent handoff, pass work between agents, handoff note, session handoff, agent to agent context, continue in new session, handover]
agents: [orchestrator, project-memory]
---
# Hand Off Work Between Agents

Every transfer of work carries a short, structured note that lets the next agent continue without rereading history or repeating finished steps.

## When to use
- A planner hands a plan to an implementer, or an implementer to a reviewer.
- A long session ends and a fresh one must continue the task.
- Work moves between different models, tools or people.
- Receivers keep redoing work or asking questions the sender already answered.

## Steps
1. Use one fixed handoff format for every transfer, saved as a file next to the work:
   ```
   # Handoff: <task id>
   Goal: <one sentence and acceptance criteria>
   State: <done / in progress / blocked, per sub-task>
   Artifacts: <paths, branches, commit hashes, URLs>
   Evidence: <tests run and results, commands and exit codes>
   Decisions: <choice, reason, rejected alternatives>
   Open questions: <what is unknown, who can answer>
   Next step: <the single next action>
   Do not: <constraints, files not to touch>
   ```
2. Write facts, not narrative. Reference files and commits instead of pasting their content.
3. Make the next step concrete enough to start immediately: a file, a command, or a test to write.
4. Include negative knowledge: approaches tried that failed and why, so the receiver does not retry them.
5. Size limit: keep it under about 60 lines. If longer, the task should be split.
6. The receiver starts by restating goal and next step and verifying artifacts exist (branch present, tests still pass). Mismatches go back to the sender or lead before work starts.
7. On completion, the receiver appends its own section rather than rewriting history, keeping an audit trail.

## Checks (done when)
- Every handoff file has all sections filled or marked "none".
- All referenced artifacts exist and are reachable by the receiver.
- The receiver verified state before acting.
- No finished step was repeated after the handoff.

## Pitfalls
- Passing the whole transcript: it is expensive and the key points get lost. Summarize to the format.
- "Almost done" states: say exactly what is done and what is not.
- Missing failed attempts: the receiver wastes time on dead ends.
- Unverifiable claims like "tests pass": include the command and result.
- Handoffs in chat only: they vanish. Save them as files with the work.
