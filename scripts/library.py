#!/usr/bin/env python3
"""The skill library: hundreds of focused playbooks that cost nothing until a task needs one.

  library.py search "<task>" [--top N] [--json]   best playbooks for a task
  library.py show <id>                            print one playbook
  library.py list [category]                      ids by category
  library.py index                                rewrite library/INDEX.md (the catalogue chat AIs read)
  library.py check                                validate every playbook (CI runs this)
  library.py --selftest

Files live in library/<category>/<id>.md with frontmatter: name, description, category, triggers, agents.
They are plain files, not registered skills, so they add zero tokens at session start; the router and the
skill picker load only the ones a task needs. Stdlib only. Exit: 0 ok, 1 check failed, 2 usage.
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "library"
AGENTS = ROOT / "agents"
STOP = {"the", "and", "for", "with", "from", "into", "that", "this", "your", "you", "use", "when", "how",
        "make", "build", "add", "app", "want", "need", "please", "help", "can", "get", "new", "using", "what"}


def parse_list(v):
    v = v.strip()
    if v.startswith("[") and v.endswith("]"):
        v = v[1:-1]
    return [x.strip().strip("'\"") for x in v.split(",") if x.strip().strip("'\"")]


def load(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    for k in ("triggers", "agents"):
        meta[k] = parse_list(meta.get(k, ""))
    meta["path"] = path.relative_to(ROOT).as_posix()
    meta["folder"] = path.parent.name
    meta["lines"] = text.count("\n") + 1
    meta["body"] = text[m.end():] if m else text
    return meta


def all_skills():
    return [load(p) for p in sorted(LIB.glob("*/*.md"))]


def words(text):
    return {w for w in re.findall(r"[a-z0-9+#.]{3,}", text.lower()) if w not in STOP}


def score(skill, low, ws):
    s = 0
    for t in skill["triggers"]:
        t = t.lower()
        if t and re.search(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", low):
            s += 4 if " " in t else 3
    s += 2 * len(ws & set(skill.get("name", "").split("-")))
    s += min(2, len(ws & words(" ".join(skill["triggers"]))))  # partial trigger hits, capped so phrases still win
    s += len(ws & words(skill.get("description", "")))
    return s


def search(text, top=5, skills=None):
    low = text.lower()
    ws = words(text)
    ranked = [(score(k, low, ws), k) for k in (skills or all_skills())]
    ranked = [(s, k) for s, k in ranked if s >= 3]
    ranked.sort(key=lambda x: (-x[0], x[1].get("name", "")))
    return [dict(k, score=s) for s, k in ranked[:top]]


def check():
    errs = []
    agent_ids = {p.stem for p in AGENTS.glob("*.md")} - {"README"}
    seen = {}
    skills = all_skills()
    for k in skills:
        where = k["path"]
        for key in ("name", "description", "category"):
            if not k.get(key):
                errs.append(f"{where}: missing {key}")
        if k.get("name") and k["name"] != Path(where).stem:
            errs.append(f"{where}: name {k['name']} does not match the file name")
        if k.get("category") and k["category"] != k["folder"]:
            errs.append(f"{where}: category {k['category']} does not match folder {k['folder']}")
        if k.get("name") in seen:
            errs.append(f"{where}: duplicate id, also {seen[k['name']]}")
        seen[k.get("name")] = where
        if not 3 <= len(k["triggers"]) <= 15:
            errs.append(f"{where}: needs 3 to 15 triggers, has {len(k['triggers'])}")
        bad = [a for a in k["agents"] if a not in agent_ids]
        if bad:
            errs.append(f"{where}: unknown agents {bad}")
        if not 25 <= k["lines"] <= 160:
            errs.append(f"{where}: {k['lines']} lines, keep 25 to 160")
        for section in ("## When to use", "## Steps"):
            if section not in k["body"]:
                errs.append(f"{where}: missing section {section}")
        if len(k.get("description", "")) > 220:
            errs.append(f"{where}: description over 220 characters")
    index = LIB / "INDEX.md"
    if skills and (not index.is_file() or index.read_text(encoding="utf-8") != render_index(skills)):
        errs.append("library/INDEX.md is out of date: run python3 scripts/library.py index")
    return errs, len(skills)


def render_index(skills):
    cats = {}
    for k in skills:
        cats.setdefault(k["folder"], []).append(k)
    out = ["# Skill library", "",
           f"{len(skills)} focused playbooks in {len(cats)} categories. None of them loads at session start: "
           "`python3 scripts/library.py search \"<task>\"` (or the skill picker hook) picks the ones a task needs. "
           "Chat AIs without a shell: find the row, then fetch `library/<category>/<id>.md`.", ""]
    for cat in sorted(cats):
        out += [f"## {cat} ({len(cats[cat])})", "", "| id | use it to |", "|---|---|"]
        out += [f"| [{k['name']}]({k['folder']}/{k['name']}.md) | {k['description'].replace('|', '/')} |" for k in cats[cat]]
        out.append("")
    return "\n".join(out)


def selftest():
    fake = [{"name": "postgres-query-tuning", "description": "Find and fix slow Postgres queries with EXPLAIN",
             "triggers": ["slow query", "postgres", "explain analyze"], "agents": [], "folder": "data"},
            {"name": "react-testing", "description": "Test React components with Testing Library",
             "triggers": ["react test", "testing library", "jest"], "agents": [], "folder": "frontend"}]
    got = search("my postgres query is slow, run explain analyze", skills=fake)
    assert got and got[0]["name"] == "postgres-query-tuning", got
    assert search("write a poem about rain", skills=fake) == []
    assert search("add react test with testing library", skills=fake)[0]["name"] == "react-testing"
    assert "| [react-testing](frontend/react-testing.md)" in render_index(fake)
    print("library selftest: PASS")
    return 0


def main(argv):
    if not argv:
        print(__doc__, file=sys.stderr)
        return 2
    cmd, rest = argv[0], argv[1:]
    if cmd == "--selftest":
        return selftest()
    if cmd == "search" and rest:
        top, parts, it = 5, [], iter(rest)
        for a in it:
            if a == "--top":
                top = int(next(it, "5"))
            elif a != "--json":
                parts.append(a)
        hits = search(" ".join(parts), top)
        if "--json" in rest:
            print(json.dumps([{k: h[k] for k in ("name", "category", "path", "description", "agents", "score")} for h in hits], indent=1))
        else:
            for h in hits:
                print(f"{h['path']}  {h['description']}")
        return 0
    if cmd == "show" and rest:
        hit = [k for k in all_skills() if k.get("name") == rest[0]]
        if not hit:
            print(f"no playbook {rest[0]}; try: library.py search \"{rest[0]}\"", file=sys.stderr)
            return 2
        print((ROOT / hit[0]["path"]).read_text(encoding="utf-8"))
        return 0
    if cmd == "list":
        for k in all_skills():
            if not rest or k["folder"] == rest[0]:
                print(f"{k['folder']}/{k['name']}")
        return 0
    if cmd == "index":
        (LIB / "INDEX.md").write_text(render_index(all_skills()), encoding="utf-8")
        print("library/INDEX.md written")
        return 0
    if cmd == "check":
        errs, n = check()
        for e in errs:
            print(e)
        print(f"library: {n} playbooks, {len(errs)} problems")
        return 1 if errs else 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main(sys.argv[1:]))
