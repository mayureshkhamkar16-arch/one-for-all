---
name: agent-harness-construction
description: Builds a minimal, testable agent harness (loop, tools, state, stop rules) around an LLM; use when starting a new agent or replacing a brittle one.
category: agents
triggers: [agent harness, build an agent, agent loop, tool calling loop, agent scaffold, agent runtime, tool use agent]
agents: [ai-engineering-master, orchestrator]
---
# Build an Agent Harness

A small, observable loop that sends messages to a model, executes the tools it asks for, feeds results back, and stops for a clear reason every time.

## When to use
- You are starting an agent from scratch and want the smallest loop that works.
- An existing agent hangs, loops forever, or fails silently on tool errors.
- You need to swap model providers without rewriting tool code.
- You want every run to be replayable from a log for debugging and evals.

## Steps
1. Write the contract first: one input (task plus context), one output (final answer or structured result), and a list of allowed tools. Anything not on the list is refused.
2. Define each tool as a typed function plus a JSON Schema for its arguments. Keep descriptions to what it does, when to use it, and what it returns. Validate arguments against the schema before running.
3. Implement the core loop with hard limits:
   ```python
   for turn in range(MAX_TURNS):          # e.g. 25
       resp = model.call(messages, tools=TOOL_SPECS)
       messages.append(resp.message)
       if not resp.tool_calls:
           return resp.text                # natural stop
       for call in resp.tool_calls:
           result = run_tool(call)          # never raises; returns ok or error payload
           messages.append(tool_result(call.id, result))
   raise TurnLimitExceeded(messages)
   ```
4. Make `run_tool` total: catch exceptions, apply a per-tool timeout (for example 30 s), truncate output to a byte cap (for example 20 KB) with a note saying it was cut, and return errors as tool results so the model can recover.
5. Track a budget alongside turns: input plus output tokens and wall-clock time. Stop with a distinct reason (`turn_limit`, `token_budget`, `timeout`, `done`, `error`) and return it with the result.
6. Separate state: the message list is conversation state; durable facts (files written, IDs created) go in a small run record so a resume does not depend on replaying prose.
7. Log every model request and tool call as JSON lines with run ID, turn, tool name, duration, token counts and stop reason. Redact secrets before writing.
8. Put the provider call behind one adapter function so swapping models changes one file.
9. Add a fake model for tests that returns scripted tool calls; test the loop, limits and error paths without network access.

## Checks (done when)
- A scripted fake-model test covers: natural stop, tool error recovery, turn limit, and malformed tool arguments.
- Every run returns an explicit stop reason, never just an exception trace.
- Tool outputs above the cap are truncated with a visible marker.
- A run can be reconstructed from its JSON log alone.
- Destructive tools require an explicit allow flag or approval step.

## Pitfalls
- Letting tool exceptions crash the loop: the model never sees the error and cannot retry. Return errors as results.
- No turn or token cap: a confused model burns budget in a loop. Always set both.
- Dumping full tool output into context: one large file read can evict the task. Truncate and summarize.
- Vague tool descriptions that overlap: the model picks the wrong one. Make each tool's purpose and boundary distinct.
- Mixing provider-specific message formats into tool code: keep conversion inside the adapter.
