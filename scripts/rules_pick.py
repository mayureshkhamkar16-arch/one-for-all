#!/usr/bin/env python3
"""Pick the language rule files that apply to a task, by trigger word or file extension.

  rules_pick.py "add a razorpay webhook in php" app.php
  rules_pick.py --selftest

Prints the matching rules/*.md paths (most specific first), then each language's topic files from
rules/<lang>/: patterns always, security, testing and performance when the task is about them. Used by the router/agents to load
only the rules a task needs. Stdlib only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REG = ROOT / "rules" / "registry.json"
# topic files in rules/<lang>/; patterns always comes with a language, the others only when the task asks
TOPICS = {
    "security": r"secur|auth|login|session|token|password|secret|xss|csrf|inject|sanitiz|webhook|payment|upload|permission",
    "testing": r"\btests?\b|testing|tdd|spec\b|coverage|e2e|unit|mock|fixture",
    "performance": r"slow|fast|perf|latency|optimi[sz]|speed|memory|cache|n\+1|throughput|bundle size",
}


def pick(text, paths=()):
    reg = json.loads(REG.read_text(encoding="utf-8"))["languages"]
    low = text.lower()
    hits = {}
    for lid, meta in reg.items():
        score = 0
        for t in meta["triggers"]:
            if re.search(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", low):  # whole word: "go" not in "django"
                score += 2
        for ext in meta["extensions"]:
            if any(str(p).lower().endswith(ext.lower()) for p in paths):
                score += 3
        if score:
            hits[meta["file"]] = score
    mains = [f for f, _ in sorted(hits.items(), key=lambda kv: -kv[1])]
    topics = ["patterns"] + [t for t, rx in TOPICS.items() if re.search(rx, low)]
    extra = [f"rules/{Path(f).stem}/{t}.md" for f in mains for t in topics]
    return mains + [f for f in extra if (ROOT / f).is_file()]


def _selftest():
    cases = [
        ("add a razorpay webhook", ["app.php"], "rules/php.md"),
        ("build a react hook for scroll", [], "rules/react.md"),
        ("optimize this postgres query", [], "rules/sql.md"),
        ("write a github actions workflow", ["ci.yml"], "rules/yaml.md"),
        ("secure the login flow in my django app", [], "rules/django/security.md"),
        ("the go service is slow", ["main.go"], "rules/go/performance.md"),
        ("add tests for the rust parser", ["lib.rs"], "rules/rust/testing.md"),
        ("refactor the django views", [], "!rules/go.md"),
    ]
    ok = True
    for text, paths, expect in cases:
        got = pick(text, paths)
        hit = expect[1:] not in got if expect.startswith("!") else expect in got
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
