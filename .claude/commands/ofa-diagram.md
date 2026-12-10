---
description: Draw the right diagram for the question (14 UML types + C4 + ERD + DFD + BPMN + flowchart + Gantt + journey + mindmap). Mermaid default; PlantUML or D2 when needed.
---

Load `one-for-all`. Invoke `diagram-maker`. Follow `references/33-diagrams.md`.

Steps:

1. Pick the one diagram type that answers the question.
2. Grep the repo for the symbols or services the diagram shows.
3. Draft in Mermaid first. PlantUML for diagrams Mermaid does not render. D2 for > 60 nodes.
4. Validate locally if the CLI is installed; record the source otherwise.
5. Trim to ≤ 12 nodes per view; split into subgraphs or C4 levels.
6. Write two paragraphs: what it shows, which assumptions make it true.
7. Embed in the owning doc (ADR, RFC, HLD, etc.) or save to `.ofa/maps/`.
8. Receipt.

Question or target: $ARGUMENTS
