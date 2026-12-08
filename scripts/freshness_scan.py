#!/usr/bin/env python3
"""List stale `as_of` dates across installed skills (stdlib only).

  freshness_scan.py [SKILLS_DIR ...] [--max-days 60] [--today YYYY-MM-DD] [--fail] [--json]

Finds `as_of 2026-10-17` / `as_of: 2026-10-17` / `as_of=2026-10-17` in .md/.py/.json/.txt/.sh/.mjs/.ts files, groups per skill and
file, and flags those older than --max-days (default 60; see references/15 UC-03 for per-class limits). A stale date means
"re-verify before quoting", not "wrong". Default dir: the parent of this skill (sibling skills).
Exit: 0 · 1 when --fail and something is stale · 2 usage error.
"""
import datetime
import json
import os
import re
import sys

RX = re.compile(r"as_of[\s:=]+[`\"']?(\d{4}-\d{2}-\d{2})")
EXT = {".md", ".py", ".json", ".txt", ".sh", ".mjs", ".ts", ".js", ".yml", ".yaml"}


def scan(dirs, today, max_days):
    rows = []
    for base in dirs:
        for root, subdirs, files in os.walk(base):
            subdirs[:] = [d for d in subdirs if d not in {"node_modules", ".git", "__pycache__"}]
            for fn in files:
                if os.path.splitext(fn)[1] not in EXT:
                    continue
                p = os.path.join(root, fn)
                try:
                    txt = open(p, encoding="utf-8", errors="ignore").read()
                except OSError:
                    continue
                dates = set(RX.findall(txt))
                if not dates:
                    continue
                for d in dates:
                    try:
                        dt = datetime.date.fromisoformat(d)
                    except ValueError:
                        continue
                    age = (today - dt).days
                    rel = os.path.relpath(p, base)
                    skill = rel.split(os.sep)[0]
                    rows.append({"skill": skill, "file": rel, "as_of": d, "age_days": age, "stale": age > max_days})
    return rows


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    dirs, max_days, today, fail, as_json = [], 60, datetime.date.today(), False, False
    i = 0
    try:
        while i < len(argv):
            a = argv[i]
            if a == "--max-days":
                max_days = int(argv[i + 1]); i += 1
            elif a == "--today":
                today = datetime.date.fromisoformat(argv[i + 1]); i += 1
            elif a == "--fail":
                fail = True
            elif a == "--json":
                as_json = True
            elif a.startswith("--"):
                raise ValueError(f"unknown option {a}")
            else:
                dirs.append(a)
            i += 1
    except (IndexError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if not dirs:
        dirs = [os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))]
    for d in dirs:
        if not os.path.isdir(d):
            print(f"error: not a directory: {d}", file=sys.stderr)
            return 2
    rows = scan(dirs, today, max_days)
    stale = [r for r in rows if r["stale"]]
    if as_json:
        print(json.dumps({"today": today.isoformat(), "max_days": max_days, "stale": stale, "total": len(rows)}, indent=2))
    else:
        print(f"today={today} max_days={max_days} dated-files={len(rows)} stale={len(stale)}")
        for r in sorted(stale, key=lambda r: -r["age_days"])[:60]:
            print(f"  STALE {r['age_days']:>4}d  {r['skill']}/{r['file']}  as_of {r['as_of']}")
        if stale:
            print("Re-verify the volatile facts in these files (UC-03) before quoting them; record deltas as skill_patches.")
    return 1 if (fail and stale) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
