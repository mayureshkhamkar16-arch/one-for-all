# 25 - Model routing

Pick the right model for each subtask, inside one session. Save tokens and wall time without dropping quality. Load this when the harness supports model switching (Claude Code `--model`, Codex `-m`, OpenRouter, or any wrapper that accepts a model id per call). On harnesses that do not, the orchestrator still records what model it would have picked and reports the hypothetical savings.

## Principles

1. **Hard work deserves the biggest brain.** Plans that shape weeks of code, legal interpretation, cross-file refactors, and ambiguous specs run on the biggest reasoning model.
2. **Narrow work does not.** Lint fixes, JSON transforms, renames, boilerplate, one-file edits, obvious tests, style-only prose runs on the smallest capable model.
3. **Never mid-step downgrade a plan.** If the plan phase ran on the big model, the build phase re-reads the plan on the big model for the first slice to confirm scope, then slices run on the smaller model.
4. **Latency is quality on interactive flows.** For UI prototyping and iterative design, a slightly less perfect answer in 2 seconds beats a perfect one in 20.
5. **Tools are cheap, context is not.** Prefer tool calls over giant context dumps. Feed small models only what they need.

## Default model map (adjust to what your harness offers)

The names are generic classes; map them to your current provider at the top of your harness config.

| Class | Use for | Typical latency |
|---|---|---|
| XL (top reasoning) | plan, legal, security review, architecture, DP recurrences, multi-file refactors, incident forensics, hard algorithms | 10-45 s |
| L (balanced) | code generation, PR review, test writing, SQL, data modelling, non-trivial debugging, design copy | 3-15 s |
| M (fast) | rename, dedupe, JSON, YAML, config edits, simple component scaffolds, straight string transforms, lint-rule fixes | 1-5 s |
| S (micro) | title case, filename normalisation, checksum, URL encoding, trivial boolean flips, one-line summaries | sub-1 s |

Current provider-to-class suggested bindings (verify against the serving provider; if the harness is Claude Code and a model is unknown, call `get_session` first):

- Anthropic family: Opus or Fable at XL; Sonnet at L; Haiku at M. S is "same as M" if no smaller class is served.
- OpenAI family: the largest reasoning model at XL; 4o or equivalent at L; a flash or mini at M; sub-mini at S.
- Google family: the largest Gemini pro at XL; a flash pro at L; flash at M; flash lite at S.
- Local models: a 70B-class at L; a 13B to 34B at M; a 3B to 8B at S.

## Task to class table

| Task class | Class | Reason |
|---|---|---|
| AG1 grill message | L | Reads the brief and research, writes every open question once with a recommended answer |
| AG2 plan + preview | **XL** | Shapes the next week |
| AG3 design direction | L | Needs taste + brevity, not reasoning |
| BUILD first slice | **XL** | Re-reads plan, confirms scope |
| BUILD routine slice | L | Known recipe |
| BUILD boilerplate, renames, config | M | Deterministic |
| Test writing (new logic) | L | Creativity needed for cases |
| Test fixing (red to green) | M | Localized |
| Legal advice interpretation | **XL** | Ambiguity cost is high |
| Legal advice formatting | M | Deterministic shape |
| Security review of a diff | **XL** | Missing one bug hurts |
| Security routine checks (headers, missing CSRF) | L | Known checklist |
| DSA plan + recurrence | **XL** | Correctness first |
| DSA code once plan is fixed | L | Translation |
| Architecture diagram labels | L | Short labels |
| Architecture discovery (archify) | M | Mostly glob + grep |
| PR review (whole diff) | L | Catches most bugs cheaply |
| PR review (security-tagged files) | **XL** | Upgrade for risk |
| Receipt writing | S | One paragraph |
| Ledger entry formatting | S | Fill in template |
| Text hygiene fix | S | Script already catches most |
| Caption + metadata extraction | M | Structured |
| Translation | L | Nuance |
| Commit message | M | Short, specific |
| Release notes (public) | L | Reads diff + ledger |
| Design copy (hero, CTA) | **XL** | Hardest writing in the whole stack |
| Design system naming | L | Reads tokens |
| Motion timing + spring values | M | Follows reference |
| Data cleanup (CSV, JSON) | M | Transforms |
| Code explanation (one file) | L | Reads + summarises |
| Code explanation (whole repo) | M | Uses graph, not raw code |

## Fallbacks

- If the harness refuses or the model is overloaded, step down one class and note the swap in the receipt. Never silently retry with a worse model on a task flagged XL; the user needs to know a plan was built on L.
- If the harness supports `OFA_MODEL_<CLASS>=<id>` env vars, respect them. The orchestrator reads them at session start.
- If no routing is available, run everything on one model and report the forgone savings in the DELIVER summary.

## Token discipline, interlocked with routing

- Small model, small context. Never hand a 50-file dump to M or S; use the knowledge graph (`understand-anything`) to pull only the paths the task touches.
- XL gets to see the plan, the most touched three files, the ledger entries that match the task class, and nothing else. Never the full repo.
- Receipts write the class picked and the token count. The orchestrator surfaces the running total in DELIVER.

## Reality check

- Not every provider lets you choose a model per subtask. On Claude Code, `--model` is session-level; routing then becomes: pick the class for the hardest subtask, run the session there, and defer cheap subtasks to scripts and deterministic transforms so the big model does not waste tokens on them.
- On OpenRouter or custom gateways, per-call switching is possible; `scripts/model_pick.py` prints the class name and the harness picks the model.
- On tiny local-only setups, every task runs on the same 7B; the table still helps because it names the tasks that will suffer there (XL rows) and should be escalated to a bigger model on a cloud call.
