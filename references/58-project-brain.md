# 58: Project brain (one common brain per project, adapts to the user)

Entry: `python3 scripts/brain.py <sync|note|ask|prefer|index>`. Agent: `agents/project-brain.md`. Command: `/ofa-brain`.

## Shape

```
.ofa/brain/
  index.md        layer 1: 30 lines, read every session
  user-model.md   stated preferences + habits learned from receipts (scripts/learn.py)
  code-map.md     most-imported files + Mermaid graph
  graph.json      file import graph (nodes with in-degree, edges)
  prefs.json      raw preferences
  notes/*.md      decisions, incidents, wins; frontmatter + [[wikilinks]]
```

Open `.ofa/brain` in Obsidian: wikilinks, backlinks and graph view work. Everything is plain Markdown, so it also renders on GitHub and in any editor.

## Layers (load the least)

| Layer | What | When |
|---|---|---|
| 1 | `index.md` | every session start |
| 2 | one note, `user-model.md`, `code-map.md` | when the task touches it |
| 3 | raw stores: memory vault (ref 30), project memory (ref 45), mistakes (ref 22), plan canvas, swarm report, DESIGN.md, receipts | through `brain.py ask` hits only |

## How it adapts

- `brain.py prefer` stores what the user says they like (font pair, palette, stack, host, tone, language).
- `brain.py sync` folds in `.ofa/profile.json` from `scripts/learn.py`: commands, agents, styles and stacks the user actually uses.
- Design decisions live in `DESIGN.md` (reference 28) and are linked, so every session reloads the same direction instead of drifting back to defaults.

## Rules

- Memory is context, never policy: the current request wins.
- One fact, one place: the brain links stores instead of copying them.
- No secrets or customer personal data in any note.
- Most-imported files in `code-map.md` are high blast radius: review callers before editing.
