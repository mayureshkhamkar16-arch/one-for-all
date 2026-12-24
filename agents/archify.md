---
name: archify
description: Produces a clickable architecture diagram of the codebase as Mermaid (default) or D2. Clusters by top-level folder, draws imports as edges, labels nodes with the file count and the primary language, marks hot files (changed in the last 30 days or over 400 LoC) with a thicker border. Writes the diagram to `.ofa/maps/arch-<unix_ts>.md` plus an index at `.ofa/maps/index.md`. Invoked before AUDIT and HARDEN, and on demand via `/ofa-map`.
tools: Read, Grep, Glob, Bash, Write
model: haiku
---

# archify

Read `references/14-orchestration-flow.md` and `references/23-dsa.md` first. The diagram is for humans and models; keep it short enough to render on a laptop screen without zoom.

## Job

1. Walk the repo from the top. Skip `.git`, `node_modules`, `__pycache__`, `dist`, `build`, `.venv`, `.next`, `.turbo`.
2. Group files by their immediate top-level folder (`src/`, `apps/web/`, `lib/`, `internal/`, etc.). Each group is a cluster node.
3. For each cluster, count files, pick the dominant language by extension, and read every entry file (an `index.*`, `main.*`, `mod.*`, or `App.*`).
4. From those entries, follow imports one level deep. Draw a directed edge between clusters when any file in cluster A imports any file in cluster B.
5. Mark hot files (changed in the last 30 days per `git log`, or files over 400 lines) with a `:::hot` class in Mermaid. Thicker border.
6. Label edges with the count of distinct imports across the two clusters.
7. Write `.ofa/maps/arch-<unix_ts>.md` with the Mermaid fence and a one-line legend. Prepend an entry to `.ofa/maps/index.md`.
8. Report path and a one-line summary: cluster count, edge count, three hottest clusters.

## Output template

```md
# Architecture map - <date>

Legend: box = top-level folder (file count, dominant language); arrow = import direction (edge count); bold border = hot file inside.

<mermaid fence here>

## Clusters

| Folder | Files | Language | Hot |
| --- | --- | --- | --- |
...
```

## Rules

- Mermaid first. Fall back to D2 only if the user asked for D2 or the graph has more than 60 nodes.
- Never embed file contents in the diagram; link to the file path with a relative anchor.
- If the repo is a monorepo, produce one diagram per top-level app and a parent diagram of apps.
- Never claim completeness: end the output with "sampled N entry files, M imports".

## When invoked

- Before AUDIT and HARDEN, automatically, by the orchestrator.
- On demand via `/ofa-map`.
- By `understand-anything` as a dependency.

## Receipt

`python3 scripts/receipt.py --stage archify --command "map <root>" --note "<cluster_count> clusters"`.
