---
name: parallel-execution
description: Splits work into independent tasks and runs agents in parallel with bounded concurrency and a merge step; use when tasks do not depend on each other.
category: agents
triggers: [run agents in parallel, parallel subagents, fan out, concurrent tasks, speed up agent, parallel tool calls, fan out fan in]
agents: [orchestrator, research-streams]
---
# Run Agent Work in Parallel

Independent tasks run at the same time under a concurrency cap, each with its own context, and their results merge into one checked output.

## When to use
- Several searches, file reviews or analyses do not depend on each other.
- One long sequential run is slow and its steps share no state.
- You want separate contexts so one task's noise does not pollute another.
- You need several independent opinions on the same input.

## Steps
1. Build the dependency list. Write each task with its inputs and outputs; any task that needs another's output is sequential. Only tasks with no edges run in parallel.
2. Check for shared write targets. Two tasks editing the same file, table or branch are not independent: split by file or give each its own workspace.
3. Give each worker a self-contained brief: goal, inputs (paths, IDs), allowed tools, output format, and limits. Workers do not see each other's context.
4. Define the output contract, for example JSON with `task_id`, `status`, `result`, `evidence`, so the merge step can parse it without guessing.
5. Bound concurrency: start with 3 to 5 workers. Respect provider rate limits (requests and tokens per minute) and local resources; add backoff with jitter on rate-limit errors.
6. Set a per-worker timeout and budget. A slow or failed worker returns a `failed` record; the batch does not wait forever.
7. Merge: collect all records, dedupe overlapping findings, resolve conflicts explicitly (note both, or rerun a tie-breaker), and list failed tasks.
8. Verify the merged result once, with the same checks you would apply to a sequential run.
9. Compare wall time and total cost to the sequential version; parallel runs cost the same tokens or more, they only save time.

## Checks (done when)
- Every parallel task has no dependency on another running task.
- No two workers write to the same target.
- Each worker returns the agreed structured output or a failed record.
- Concurrency, timeouts and budgets are set in code.
- The merged result lists failures and conflicts explicitly.

## Pitfalls
- Parallelizing dependent steps: workers act on stale inputs. Map dependencies first.
- Shared files: concurrent edits overwrite each other. Isolate workspaces.
- Unbounded fan-out: rate limits trigger and everything retries. Cap workers.
- Free-text outputs: merging becomes guesswork. Use a schema.
- Expecting lower cost: parallelism buys time, not tokens.
