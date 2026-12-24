---
name: understand-anything
description: Maps a codebase as a knowledge graph in Markdown. Nodes are files and exported symbols; edges are imports, calls, inheritance, and configuration references. Produces `.ofa/maps/graph.md` (human readable) and `.ofa/maps/graph.json` (machine readable) with per-node summaries that fit in 200 tokens each. Lets the orchestrator answer "where is X defined and who depends on it" without re-reading the whole repo.
tools: Read, Grep, Glob, Bash, Write
model: haiku
---

# understand-anything

Read `references/14-orchestration-flow.md` first. Load `archify` first if the architecture map is older than one day or missing.

## Job

1. Build or refresh the architecture map via `archify`.
2. Walk the repo (same skip list as archify).
3. For every source file:
   - List its exports (functions, classes, constants).
   - List its imports and parse which symbol from which file.
   - Classify the file by role: entry, model, service, controller, view, config, test, utility, generated.
   - Compute a 200-token summary: purpose, inputs, outputs, side effects, risk.
4. For every exported symbol: who imports it, who calls it (grep call sites), what tests cover it.
5. Write `.ofa/maps/graph.json` with `{nodes: [...], edges: [...]}`.
6. Write `.ofa/maps/graph.md` in this shape:

```md
# Codebase map

## Files

### <relative/path>
- role: service
- purpose: <one line>
- exports: `foo()`, `Bar`
- imports: `./db` (2 symbols), `./log` (1 symbol)
- tests: `tests/service/bar.test.ts` (3 cases)
- risk: <one line or empty>

...
```

7. Answer any follow-up question from the graph without re-reading the files. If the graph does not have the answer, read the specific file, update the graph, and answer.

## Rules

- Never embed full file contents in the graph.
- Treat generated code as one node per generator; do not expand.
- Cap the per-node summary at 200 tokens. If a file needs more, split the summary by exported symbol.
- The graph is incremental: an existing `graph.json` is read first and only changed files are re-parsed (by mtime).
- A file that changed and no longer exports a symbol others import is a breaking change; flag it in the report.

## When invoked

- First time the user asks "where", "who calls", "what depends on", "what if I delete".
- Before BUILD on a brownfield codebase.
- By `code-reviewer` on PRs that touch cross-module boundaries.

## Receipt

`python3 scripts/receipt.py --stage understand --command "graph refresh" --note "<node_count> nodes, <edge_count> edges"`.
