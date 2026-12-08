#!/usr/bin/env python3
"""Mistake ledger for the master-brain protocol (stdlib only).

  mistakes.py add --domain D --title T [--why W] [--avoid A] [--check C] [--source URL] [--tag VERIFIED|REPORTED|UNVERIFIED]
  mistakes.py list --domain D
  mistakes.py search TEXT [--days N]
  mistakes.py promote --domain D

Curated ledgers ship in knowledge/mistakes/<domain>.md. Local additions go to .ofa/mistakes/<domain>.md
(gitignored). `promote` appends local entries missing from the curated file so they can be reviewed and committed.
Entry format: one line, fields separated by " | ". Duplicate titles are skipped.
"""
import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURATED = ROOT / "knowledge" / "mistakes"
LOCAL = Path.cwd() / ".ofa" / "mistakes"
DOMAIN_RX = re.compile(r"^[a-z][a-z0-9-]{1,30}$")
FIELDS = ("title", "why", "avoid", "check", "source", "tag", "date")


def clean(s):
    return re.sub(r"\s+", " ", (s or "").replace("|", "/")).strip()


def fmt(e):
    return "- " + " | ".join(f"{k}: {clean(e.get(k, ''))}" for k in FIELDS)


def parse(path):
    out = []
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("- title:"):
                e = {}
                for part in line[2:].split(" | "):
                    k, _, v = part.partition(": ")
                    e[k.strip()] = v.strip()
                out.append(e)
    return out


def titles(entries):
    return {e.get("title", "").lower() for e in entries}


def add(domain, e):
    path = LOCAL / f"{domain}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    if clean(e["title"]).lower() in titles(parse(path)) | titles(parse(CURATED / f"{domain}.md")):
        print("duplicate, skipped")
        return 0
    e["date"] = datetime.date.today().isoformat()
    e.setdefault("tag", "REPORTED")
    new = not path.is_file()
    with path.open("a", encoding="utf-8") as f:
        if new:
            f.write(f"# Local mistakes: {domain}\n\n")
        f.write(fmt(e) + "\n")
    print(f"added to {path}")
    return 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, args, i = argv[0], {}, 1
    pos = []
    while i < len(argv):
        if argv[i].startswith("--") and i + 1 < len(argv):
            args[argv[i][2:]] = argv[i + 1]
            i += 2
        else:
            pos.append(argv[i])
            i += 1
    dom = args.get("domain", "")
    if cmd in ("add", "list", "promote") and not DOMAIN_RX.match(dom):
        print("error: --domain must be lowercase letters, digits or hyphens", file=sys.stderr)
        return 2
    if cmd == "add":
        if not args.get("title"):
            print("error: --title is required", file=sys.stderr)
            return 2
        return add(dom, {k: args.get(k, "") for k in ("title", "why", "avoid", "check", "source", "tag")})
    if cmd == "list":
        rows = parse(CURATED / f"{dom}.md") + parse(LOCAL / f"{dom}.md")
        for e in rows:
            print(f"- {e.get('title')} || avoid: {e.get('avoid')} || check: {e.get('check')}")
        print(f"{len(rows)} entries")
        return 0
    if cmd == "search":
        needle = " ".join(pos).lower()
        days = int(args["days"]) if args.get("days", "").isdigit() else 0
        cutoff = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
        hits = 0
        for base in (CURATED, LOCAL):
            for p in sorted(base.glob("*.md")) if base.is_dir() else []:
                for e in parse(p):
                    if days and e.get("date", "0000-00-00") < cutoff:
                        continue
                    if needle in " ".join(e.values()).lower():
                        print(f"[{p.stem}] {e.get('title')} || avoid: {e.get('avoid')}")
                        hits += 1
        print(f"{hits} hits")
        return 0
    if cmd == "promote":
        have = titles(parse(CURATED / f"{dom}.md"))
        fresh = [e for e in parse(LOCAL / f"{dom}.md") if e.get("title", "").lower() not in have]
        if fresh:
            CURATED.mkdir(parents=True, exist_ok=True)
            with (CURATED / f"{dom}.md").open("a", encoding="utf-8") as f:
                for e in fresh:
                    f.write(fmt(e) + "\n")
        print(f"promoted {len(fresh)} entries")
        return 0
    print("error: unknown command", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
