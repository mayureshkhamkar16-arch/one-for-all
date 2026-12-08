---
description: Build or refresh the codebase map. Runs archify (architecture diagram) and understand-anything (file knowledge graph). Both outputs land in .ofa/maps/.
---

Load `one-for-all`. Dispatch two specialists:

1. `archify` for the Mermaid architecture diagram, written to `.ofa/maps/arch-<unix_ts>.md`.
2. `understand-anything` for the knowledge graph, written to `.ofa/maps/graph.md` and `graph.json`.

Scope: current working directory, recursive, honouring the shared skip list.

Order: archify first, then understand-anything (which reuses the clusters archify picked).

Deliverable to the user:

- Path to the architecture map.
- Path to the graph.
- Three hottest files (changed recently or over 400 LoC).
- One sentence per cluster: what it does.

Takes an optional path argument. Default: repo root.

Args: $ARGUMENTS
