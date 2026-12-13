#!/usr/bin/env python3
"""Memory Vault: durable, cross-session project memory in plain Markdown.

Pattern inspired by memsearch.

Commands:
  init      create .ofa/memory/ scaffolding with README.md, decisions/, handoffs/
  handoff   record a handoff note (end-of-session or stage transfer)
  search    progressive search across all memory files (uses ledger_search style)
  read      print one memory file, no pager
  doctor    verify the vault, stale-file warnings, broken links, duplicate titles

Usage:
  python3 scripts/memory.py init
  python3 scripts/memory.py handoff --stage build --note "finished auth; tests at 92%"
  python3 scripts/memory.py search "N+1"
  python3 scripts/memory.py read decisions/2026-12-08-auth.md
  python3 scripts/memory.py doctor
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(os.environ.get("OFA_WORK_DIR", ".ofa"))
VAULT = ROOT / "memory"
README = VAULT / "README.md"


def _ensure():
    VAULT.mkdir(parents=True, exist_ok=True)
    (VAULT / "decisions").mkdir(exist_ok=True)
    (VAULT / "handoffs").mkdir(exist_ok=True)
    (VAULT / "notes").mkdir(exist_ok=True)
    if not README.exists():
        README.write_text(
            "# Memory Vault\n\n"
            "Durable project memory. Plain Markdown is the source of truth.\n\n"
            "- `decisions/` ADR-style one-pagers.\n"
            "- `handoffs/` stage and session handoff notes.\n"
            "- `notes/` anything else that should survive the next session.\n\n"
            "Never put secrets here. Commit this folder to your repo if the project is private.\n"
        , encoding="utf-8")


def _init() -> int:
    _ensure()
    print(f"[OFA] memory vault at {VAULT.resolve()}")
    return 0


def _handoff(stage: str, note: str) -> int:
    _ensure()
    now = dt.datetime.now()
    day = now.strftime("%Y-%m-%d")
    ts = now.strftime("%H-%M-%S")
    path = VAULT / "handoffs" / f"{day}_{ts}_{stage}.md"
    path.write_text(f"# Handoff - {stage} - {day} {ts}\n\n{note}\n", encoding="utf-8")
    print(f"[OFA] wrote: {path}")
    return 0


def _read(rel: str) -> int:
    p = VAULT / rel
    if not p.exists():
        print(f"not found: {p}", file=sys.stderr)
        return 1
    print(p.read_text(encoding="utf-8"))
    return 0


def _search(query: str) -> int:
    _ensure()
    q_tokens = {t.lower() for t in re.findall(r"\w+", query)}
    results = []
    for md in VAULT.rglob("*.md"):
        text = md.read_text(encoding="utf-8", errors="ignore").lower()
        score = sum(1 for t in q_tokens if t in text)
        if score:
            # preview: first line that contains any token
            preview = ""
            for line in md.read_text(encoding="utf-8", errors="ignore").splitlines():
                if any(t in line.lower() for t in q_tokens):
                    preview = line.strip()[:160]
                    break
            results.append((score, md, preview))
    results.sort(key=lambda r: (-r[0], r[1]))
    if not results:
        print("(no matches)")
        return 0
    for score, md, preview in results[:12]:
        rel = md.relative_to(VAULT)
        print(f"  [{score}] {rel}")
        if preview:
            print(f"        {preview}")
    return 0


def _doctor() -> int:
    _ensure()
    issues = 0
    titles: dict[str, Path] = {}
    now = dt.datetime.now().timestamp()
    stale_days = 90
    for md in VAULT.rglob("*.md"):
        text = md.read_text(encoding="utf-8", errors="ignore")
        heading = next((line[2:].strip() for line in text.splitlines() if line.startswith("# ")), "")
        if heading:
            if heading in titles:
                print(f"  duplicate title '{heading}': {titles[heading]} and {md}")
                issues += 1
            else:
                titles[heading] = md
        age_days = (now - md.stat().st_mtime) / 86400
        if age_days > stale_days:
            print(f"  stale {int(age_days)}d: {md.relative_to(VAULT)}")
            issues += 1
        # broken relative links
        for m in re.finditer(r"\]\(([^)]+)\)", text):
            target = m.group(1)
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            tp = (md.parent / target).resolve()
            if not tp.exists():
                print(f"  broken link in {md.relative_to(VAULT)}: {target}")
                issues += 1
    print(f"[OFA] vault scan complete; issues={issues}")
    return 0 if issues == 0 else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("init")
    hp = sp.add_parser("handoff")
    hp.add_argument("--stage", required=True)
    hp.add_argument("--note", required=True)
    rp = sp.add_parser("read")
    rp.add_argument("rel")
    s = sp.add_parser("search")
    s.add_argument("query")
    sp.add_parser("doctor")
    args = ap.parse_args()
    return {
        "init": _init,
        "handoff": lambda: _handoff(args.stage, args.note),
        "read": lambda: _read(args.rel),
        "search": lambda: _search(args.query),
        "doctor": _doctor,
    }[args.cmd]()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main())
