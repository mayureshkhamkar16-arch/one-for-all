#!/usr/bin/env python3
"""Deterministic quality benchmark for the suite: a scorecard you can run in CI without any model call.

  quality_bench.py            # print the scorecard
  quality_bench.py --json     # machine-readable
  quality_bench.py --selftest

Measures what can be measured without an LLM: routing recall, trigger coverage, startup token
cost, text hygiene, test and rule counts. For model-judged output quality, see gold/llm-eval/.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import route  # noqa: E402


def routing():
    corpus = json.loads((ROOT / "gold" / "routing-corpus.json").read_text(encoding="utf-8"))
    rows = corpus["prompts"]
    prim = sum(1 for r in rows if r["expect"][0] in set(route.plan(r["prompt"])["specialists"]))
    full = sum(1 for r in rows if all(e in set(route.plan(r["prompt"])["specialists"]) for e in r["expect"]))
    return {"prompts": len(rows), "primary_recall": round(prim / len(rows), 3), "full_recall": round(full / len(rows), 3)}


def startup_tokens():
    total = 0
    for p in ROOT.glob("../*/SKILL.md"):
        t = p.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"^description:\s*(.*?)(?:\n[a-z_-]+:\s|\n---)", t, re.S | re.M)
        total += len((m.group(1) if m else "").strip()) // 4
    # fall back to the hub alone when field skills are not siblings
    if total == 0:
        t = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        m = re.search(r"^description:\s*(.*?)(?:\n[a-z_-]+:\s|\n---)", t, re.S | re.M)
        total = len((m.group(1) if m else "").strip()) // 4
    return total


def counts():
    langs = len(json.loads((ROOT / "rules" / "registry.json").read_text(encoding="utf-8"))["languages"])
    agents = len([f for f in (ROOT / "agents").glob("*.md") if f.name not in ("README.md",)])
    hooks = sum(len(g["hooks"]) for v in json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"].values() for g in v)
    workflows = len(list((ROOT / ".github" / "workflows").glob("*.yml"))) if (ROOT / ".github" / "workflows").is_dir() else 0
    return {"languages": langs, "agents": agents, "hooks": hooks, "workflows": workflows}


def tests():
    r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "gold/tests"],
                       cwd=ROOT, capture_output=True, text=True)
    m = re.search(r"Ran (\d+) tests", r.stderr)
    return int(m.group(1)) if m else 0


def hygiene():
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "lint_text.py"), "."],
                       cwd=ROOT, capture_output=True, text=True)
    return r.returncode == 0


def scorecard():
    return {"routing": routing(), "startup_tokens": startup_tokens(), **counts(),
            "tests": tests(), "text_hygiene_clean": hygiene()}


def main(argv):
    s = scorecard()
    if "--json" in argv:
        print(json.dumps(s, indent=2))
        return 0
    print("one-for-all quality scorecard")
    print(f"  routing: primary {s['routing']['primary_recall']}, full {s['routing']['full_recall']} over {s['routing']['prompts']} prompts")
    print(f"  startup description cost: ~{s['startup_tokens']} tokens")
    print(f"  languages {s['languages']}, agents {s['agents']}, hooks {s['hooks']}, workflows {s['workflows']}")
    print(f"  hub tests: {s['tests']}")
    print(f"  text hygiene clean: {s['text_hygiene_clean']}")
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        # routing only: must not call tests(), which would re-spawn the test suite (recursion)
        sys.exit(0 if routing()["primary_recall"] >= 0.9 and counts()["hooks"] > 0 else 1)
    sys.exit(main(sys.argv[1:]))
