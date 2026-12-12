---
name: agent-introspection-debugging
description: Debugs a misbehaving agent by replaying its trace turn by turn to find the first wrong decision; use when an agent loops, stalls or picks bad tools.
category: agents
triggers: [agent debugging, agent loops, agent stuck, wrong tool call, debug agent run, agent trace, why did the agent]
agents: [debug-loop, ai-engineering-master]
---
# Debug an Agent From Its Trace

Find the first turn where the agent went wrong, name the cause (context, tool, prompt or model), and prove the fix with a replay.

## When to use
- The agent repeats the same tool call or plan without progress.
- It stops early, claims success falsely, or ignores an instruction.
- It calls the wrong tool or passes malformed arguments.
- A model or prompt change made a previously passing task fail.

## Steps
1. Capture the full trace of one failing run: system prompt, every message, every tool call with arguments and results, token counts per turn, and stop reason. Without this, stop and add logging first.
2. Reproduce: rerun with the same inputs and temperature 0 (or the lowest the provider allows). Note whether the failure is deterministic or intermittent. For intermittent ones, run 10 times and record the failure rate.
3. Walk the trace forward and mark the first turn where a reasonable reviewer would have chosen differently. Everything after is consequence, not cause.
4. At that turn, inspect exactly what the model saw:
   - Was the needed fact in context, or truncated, summarized away, or buried?
   - Did a tool return an error, empty result, or misleading text?
   - Did two tool descriptions overlap so the choice was ambiguous?
   - Did instructions conflict (system prompt vs a file vs a tool result)?
5. Classify the cause: missing context, bad tool output, ambiguous tool spec, conflicting instructions, model capability, or harness bug (wrong message order, lost tool result ID).
6. Make the smallest fix for that class: add the fact, fix the tool's error message, sharpen one description, remove the conflict, or route to a stronger model.
7. Replay from the saved trace up to the bad turn with the fix applied, then run the full task 10 times. Compare pass rate before and after.
8. Add the case to the agent's eval set so it cannot regress silently.

## Checks (done when)
- The first wrong turn is identified with the exact message content that caused it.
- The cause is classified and the fix targets that class only.
- Pass rate on the failing task improved over at least 10 runs.
- The case is in the regression eval set.

## Pitfalls
- Fixing the last symptom: the final bad action is rarely the cause; go to the first divergence.
- Adding more prompt text for every bug: it grows conflicts. Fix tools and context first.
- Judging from one run: model behaviour is stochastic; measure a rate.
- Asking the model why it did something and trusting the answer: its explanation is generated after the fact; trust the trace.
- Debugging without the exact prompt that was sent: templates and truncation change it; log the rendered request.
