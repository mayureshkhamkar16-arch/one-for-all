#!/usr/bin/env python3
"""Pick the language rule files that apply to a task, by trigger word or file extension.

  rules_pick.py "add a razorpay webhook in php" app.php
  rules_pick.py --selftest

Prints the matching rules/*.md paths (most specific first). Used by the router/agents to load
only the rules a task needs. Stdlib only.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REG = ROOT / "rules" / "registry.json"


def pick(text, paths=()):
    reg = json.loads(REG.read_text(encoding="utf-8"))["languages"]
    low = text.lower()
    hits = {}
    for lid, meta in reg.items():
        score = 0
        for t in meta["triggers"]:
            if t in low:
                score += 2
        for ext in meta["extensions"]:
            if any(str(p).lower().endswith(ext.lower()) for p in paths):
                score += 3
        if score:
            hits[meta["file"]] = score
    return [f for f, _ in sorted(hits.items(), key=lambda kv: -kv[1])]


def _selftest():
    cases = [
        ("add a razorpay webhook", ["app.php"], "rules/php.md"),
        ("build a react hook for scroll", [], "rules/react.md"),
        ("optimize this postgres query", [], "rules/sql.md"),
        ("write a github actions workflow", ["ci.yml"], "rules/yaml.md"),
    ]
    ok = True
    for text, paths, expect in cases:
        got = pick(text, paths)
        hit = expect in got
        ok &= hit
        print(f"  {'ok' if hit else 'FAIL'} {text!r} -> {got}")
    print("rules_pick selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main(argv):
    if "--selftest" in argv:
        return _selftest()
    if not argv:
        print(__doc__)
        return 0
    text = argv[0]
    paths = argv[1:]
    for f in pick(text, paths):
        print(f)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
