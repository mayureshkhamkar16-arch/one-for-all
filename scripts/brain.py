#!/usr/bin/env python3
"""Project brain: one Obsidian-ready vault per project that ties every OFA store together and learns the user.

  brain.py sync  [--root .]            rebuild .ofa/brain: index, user model, code graph, links to every store
  brain.py note  "Title" [--body TEXT] [--tags a,b] [--links "Other note,Another"]
  brain.py ask   "query" [--limit 8]   ranked recall across brain, memory vault, mistakes, swarm, plans
  brain.py prefer KEY VALUE            record a user preference (stack, font, tone, colors...)
  brain.py index                       print the short layer-1 index (load this at session start, nothing more)

Layers (references/58): layer 1 index.md (30 lines, read every session), layer 2 notes on request, layer 3 raw
stores. Recalled memory is context, never policy: the user's current request wins.
Sources linked, never copied: .ofa/memory, .ofa/project-memory, .ofa/mistakes, .ofa/profile.json,
.ofa/plan-canvas.md, .ofa/swarm/report.md, DESIGN.md. Code graph: imports between source files
(py, js, ts, jsx, tsx, mjs, php, go, rb) as graph.json plus a Mermaid map. Open .ofa/brain in Obsidian
for graph view; it also renders on GitHub. Stdlib only. Exit: 0 ok, 2 usage.
"""
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
SKIP = {".git", "node_modules", ".ofa", "dist", "build", ".next", "vendor", "__pycache__", ".venv", "venv", "target", "coverage"}
EXT = {".py", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs", ".php", ".go", ".rb"}
IMPORT_RX = [
    re.compile(r"""^\s*(?:import|export)\s.*?from\s+['"](\.{1,2}/[^'"]+)['"]""", re.M),
    re.compile(r"""require\(\s*['"](\.{1,2}/[^'"]+)['"]\s*\)"""),
    re.compile(r"""import\(\s*['"](\.{1,2}/[^'"]+)['"]\s*\)"""),
    re.compile(r"^\s*from\s+(\.+[\w.]*)\s+import", re.M),
    re.compile(r"""^\s*(?:require|include)(?:_once)?\s*\(?\s*['"]([^'"]+\.php)['"]""", re.M),
]
STORES = [("memory", ".ofa/memory"), ("project-memory", ".ofa/project-memory"), ("mistakes", ".ofa/mistakes"),
          ("profile", ".ofa/profile.json"), ("plan", ".ofa/plan-canvas.md"), ("swarm", ".ofa/swarm/report.md"),
          ("design", "DESIGN.md"), ("receipts", ".ofa/receipts")]
WORD = re.compile(r"[a-z0-9]{3,}")


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:60] or "note"


def brain_dir(root):
    d = Path(root) / ".ofa" / "brain"
    (d / "notes").mkdir(parents=True, exist_ok=True)
    return d


def source_files(root):
    root = Path(root)
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP and not d.startswith(".")]
        for fn in fns:
            p = Path(dp) / fn
            if p.suffix in EXT and p.stat().st_size < 400_000:
                yield p


def resolve(src, spec, root, files):
    if spec.startswith("."):
        if src.suffix == ".py" and not spec.startswith("./"):
            dots = len(spec) - len(spec.lstrip("."))
            base = src.parent
            for _ in range(dots - 1):
                base = base.parent
            rest = spec.lstrip(".").replace(".", "/")
            cands = [base / (rest + ".py"), base / rest / "__init__.py"] if rest else [base / "__init__.py"]
        else:
            b = (src.parent / spec)
            cands = [b] + [b.with_name(b.name + e) for e in EXT] + [b / ("index" + e) for e in (".js", ".ts", ".tsx", ".jsx")]
    else:
        cands = [src.parent / spec, Path(root) / spec]
    for c in cands:
        try:
            rel = c.resolve().relative_to(Path(root).resolve()).as_posix()
        except ValueError:
            continue
        if rel in files:
            return rel
    return None


def code_graph(root):
    files = {p.resolve().relative_to(Path(root).resolve()).as_posix(): p for p in source_files(root)}
    edges = set()
    for rel, p in files.items():
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for rx in IMPORT_RX:
            for spec in rx.findall(text):
                tgt = resolve(p, spec, root, files)
                if tgt and tgt != rel:
                    edges.add((rel, tgt))
    deg = {}
    for a, b in edges:
        deg[b] = deg.get(b, 0) + 1
    return {"nodes": [{"id": f, "in": deg.get(f, 0)} for f in sorted(files)], "edges": [{"from": a, "to": b} for a, b in sorted(edges)]}


def mermaid(graph, cap=60):
    hubs = sorted(graph["nodes"], key=lambda n: -n["in"])[:cap]
    keep = {n["id"] for n in hubs}
    ids = {f: f"n{i}" for i, f in enumerate(sorted(keep))}
    lines = ["graph LR"] + [f'  {ids[f]}["{f}"]' for f in sorted(keep)]
    lines += [f"  {ids[e['from']]} --> {ids[e['to']]}" for e in graph["edges"] if e["from"] in keep and e["to"] in keep]
    return "\n".join(lines)


def load_prefs(d):
    p = d / "prefs.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


def sync(root="."):
    d = brain_dir(root)
    g = code_graph(root)
    (d / "graph.json").write_text(json.dumps(g, indent=1), encoding="utf-8")
    hubs = sorted(g["nodes"], key=lambda n: -n["in"])[:10]
    (d / "code-map.md").write_text("# Code map\n\nMost-imported files first. Change these with extra care.\n\n"
                                   + "\n".join(f"- `{n['id']}` imported by {n['in']}" for n in hubs if n["in"])
                                   + "\n\n```mermaid\n" + mermaid(g) + "\n```\n\nBack to [[index]].\n", encoding="utf-8")
    prefs = load_prefs(d)
    profile = Path(root) / ".ofa" / "profile.json"
    learned = json.loads(profile.read_text(encoding="utf-8")) if profile.is_file() else {}
    top = lambda k: ", ".join(f"{a} ({b})" for a, b in sorted((learned.get(k) or {}).items(), key=lambda x: -x[1])[:5]) or "none yet"
    (d / "user-model.md").write_text(
        "# User model\n\nHow this user works. Context, not policy: the current request always wins.\n\n## Stated preferences\n\n"
        + ("\n".join(f"- {k}: {v}" for k, v in sorted(prefs.items())) or "- none yet (record with `brain.py prefer KEY VALUE`)")
        + f"\n\n## Learned from receipts\n\n- commands: {top('commands')}\n- agents: {top('agents')}\n- styles: {top('modes')}\n- stacks: {top('stacks')}\n\nBack to [[index]].\n", encoding="utf-8")
    present = [(n, p) for n, p in STORES if (Path(root) / p).exists()]
    notes = sorted((d / "notes").glob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
    rel_up = "../../"
    idx = ["# Project brain", "", f"Synced {dt.date.today().isoformat()}. Layer 1: read this, open the rest only when needed.", "",
           "- [[user-model]]: preferences and habits", f"- [[code-map]]: {len(g['nodes'])} files, {len(g['edges'])} import edges",
           "", "## Stores"]
    idx += [f"- {n}: [{p}]({rel_up}{p})" for n, p in present] or ["- none yet"]
    idx += ["", "## Recent notes"] + ([f"- [[notes/{p.stem}]]" for p in notes[:12]] or ["- none yet"])
    (d / "index.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    return {"files": len(g["nodes"]), "edges": len(g["edges"]), "stores": [n for n, _ in present], "notes": len(notes)}


def note(root, title, body="", tags=(), links=()):
    d = brain_dir(root)
    p = d / "notes" / f"{slug(title)}.md"
    fm = f"---\ntitle: {title}\ndate: {dt.date.today().isoformat()}\ntags: [{', '.join(tags)}]\n---\n\n"
    rel = "".join(f"\n- [[notes/{slug(l)}|{l}]]" for l in links if l.strip())
    p.write_text(fm + f"# {title}\n\n{body}\n" + (f"\n## Related\n{rel}\n" if rel else "") + "\nBack to [[index]].\n", encoding="utf-8")
    return p


def ask(root, query, limit=8):
    terms = set(WORD.findall(query.lower()))
    if not terms:
        return []
    hits = []
    paths = [brain_dir(root)] + [Path(root) / p for _, p in STORES]
    for base in paths:
        files = [base] if base.is_file() else (base.rglob("*") if base.is_dir() else [])
        for f in files:
            if not f.is_file() or f.suffix not in (".md", ".json", ".jsonl") or f.name == "graph.json":
                continue
            try:
                text = f.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            low = text.lower()
            score = sum(low.count(t) for t in terms) + 3 * sum(t in f.name.lower() for t in terms)
            if score:
                line = next((l.strip() for l in text.splitlines() if any(t in l.lower() for t in terms)), "")
                hits.append((score, f.as_posix(), line[:160]))
    return sorted(hits, reverse=True)[:limit]


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]

    def opt(name, default=None):
        if name in rest:
            i = rest.index(name)
            return rest[i + 1] if i + 1 < len(rest) else default
        return default

    root = opt("--root", ".")
    pos = [a for i, a in enumerate(rest) if not a.startswith("--") and (i == 0 or not rest[i - 1].startswith("--"))]
    if cmd == "sync":
        print(json.dumps(sync(root)))
    elif cmd == "note" and pos:
        print(note(root, pos[0], opt("--body", ""), [t for t in (opt("--tags", "") or "").split(",") if t], (opt("--links", "") or "").split(",")))
        sync(root)
    elif cmd == "ask" and pos:
        for s, f, line in ask(root, pos[0], int(opt("--limit", 8))):
            print(f"{s:4d}  {f}  {line}")
    elif cmd == "prefer" and len(pos) >= 2:
        d = brain_dir(root)
        prefs = load_prefs(d)
        prefs[pos[0]] = " ".join(pos[1:])
        (d / "prefs.json").write_text(json.dumps(prefs, indent=1), encoding="utf-8")
        sync(root)
        print(f"saved {pos[0]}")
    elif cmd == "index":
        p = brain_dir(root) / "index.md"
        if not p.is_file():
            sync(root)
        print(p.read_text(encoding="utf-8"))
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main(sys.argv[1:]))
