#!/usr/bin/env python3
"""Progressive search over the mistake ledgers.

Pattern inspired by `memsearch`: Markdown is the source of truth, a tiny
on-disk index is a cache, recall is progressive (match, then expand, then raw).
No external dependencies; uses stdlib only.

Usage:
  python3 scripts/ledger_search.py <query>
  python3 scripts/ledger_search.py --domain dsa "in list"
  python3 scripts/ledger_search.py --refresh    # rebuild index
  python3 scripts/ledger_search.py --list       # list domains with counts
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
LEDGER_DIR = HERE / "knowledge" / "mistakes"
INDEX = HERE / ".ofa-index" / "ledger.json"

ENTRY_SPLIT = re.compile(r"^---\s*$", flags=re.MULTILINE)
HEADING = re.compile(r"^##\s+(.+)$", flags=re.MULTILINE)


def _chunks(text: str):
    for block in ENTRY_SPLIT.split(text):
        block = block.strip()
        if not block or block.startswith("# "):
            continue
        yield block


def _build() -> dict:
    out = {"entries": []}
    for md in sorted(LEDGER_DIR.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        domain = md.stem
        for block in _chunks(text):
            h = HEADING.search(block)
            title = h.group(1).strip() if h else block.split("\n", 1)[0][:80]
            digest = hashlib.sha256(block.encode()).hexdigest()[:12]
            out["entries"].append({
                "domain": domain,
                "title": title,
                "preview": block[:240].replace("\n", " "),
                "full": block,
                "hash": digest,
                "file": str(md.relative_to(HERE)),
            })
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    INDEX.write_text(json.dumps(out, indent=2), encoding="utf-8")
    return out


def _load() -> dict:
    if not INDEX.exists():
        return _build()
    return json.loads(INDEX.read_text(encoding="utf-8"))


def _rank(entries, q: str, domain: str | None):
    q_tokens = {t.lower() for t in re.findall(r"\w+", q)}
    scored = []
    for e in entries:
        if domain and e["domain"] != domain:
            continue
        hay = (e["title"] + " " + e["preview"]).lower()
        score = sum(1 for t in q_tokens if t in hay)
        if score:
            scored.append((score, e))
    scored.sort(key=lambda x: (-x[0], x[1]["domain"]))
    return [e for _, e in scored]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--domain")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--expand", action="store_true", help="print the full matching entry")
    args = ap.parse_args()

    if args.refresh:
        data = _build()
        print(f"[OFA] indexed {len(data['entries'])} entries")
        return 0

    data = _load()
    if args.list:
        counts: dict[str, int] = {}
        for e in data["entries"]:
            counts[e["domain"]] = counts.get(e["domain"], 0) + 1
        for d in sorted(counts):
            print(f"  {d}: {counts[d]}")
        return 0

    if not args.query:
        print("provide a query, or --refresh / --list", file=sys.stderr)
        return 2

    hits = _rank(data["entries"], args.query, args.domain)
    if not hits:
        print("(no matches)")
        return 0
    for e in hits[:10]:
        print(f"[{e['domain']}] {e['title']}  ({e['file']})")
        if args.expand:
            print("---")
            print(e["full"])
            print("---")
        else:
            print(f"    {e['preview']}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main())
