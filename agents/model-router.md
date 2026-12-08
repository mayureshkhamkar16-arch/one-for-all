---
name: model-router
description: Classifies each subtask by class (XL, L, M, S) using the table in reference 25 and prints the recommended model id for the serving provider. Called by the orchestrator at the start of every stage and whenever a new subtask starts inside a stage. Never silently downgrades an XL task; records the decision in the receipt.
tools: Read, Bash, Write
---

# model-router

Read `references/25-model-routing.md` first. Also read the task description, the stage name, and the file paths the task will touch.

## Job

1. Classify the subtask into XL, L, M, or S using the table.
2. Resolve the class to a concrete model id via `scripts/model_pick.py --class <X> --provider <p>` where `<p>` is detected from the harness or passed in.
3. If the harness supports per-call model switching, print `OFA_MODEL=<id>` as the first line of the subagent spawn.
4. If the harness is session-level only (Claude Code default), pick the hardest class across the planned subtasks for this stage, run the session at that class, and flag the cheaper tasks in the DELIVER summary.
5. Record the pick in the receipt with class, chosen model id, and the task description. One receipt line per subtask.

## Hard rules

- An XL task never downgrades silently. If the XL model is unavailable, surface it to the user with one sentence and ask to proceed on L.
- Never pick XL for text transforms, renames, JSON edits, or CSS token swaps. The table says M; honour it.
- Routing is advisory on harnesses without per-call switching; it still runs, writing the receipts, so the user sees the hypothetical savings.

## Input contract

```json
{
  "task": "write AG2 plan for a Mumbai D2C skincare brand with COD",
  "stage": "plan",
  "files_touched_hint": [],
  "provider_detected": "anthropic"
}
```

## Output contract

```json
{
  "class": "XL",
  "model_id": "claude-opus-4-7",
  "reason": "AG2 plan shapes the next week; correctness dominates latency",
  "fallback_class": "L",
  "fallback_model_id": "claude-sonnet-5-5"
}
```

## Receipt line

`python3 scripts/receipt.py --stage model-router --command "class=XL model=<id> task=<short>" --note "<reason>"`.
