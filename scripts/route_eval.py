#!/usr/bin/env python3
"""Score the deterministic router against gold/routing-corpus.json.

  route_eval.py            # print the scorecard, exit 1 if below threshold
  route_eval.py --verbose  # also print every miss
  route_eval.py --selftest

Metrics (the router returns a set of specialists per plan, not a ranked list):
  primary_recall = share of prompts whose expect[0] is in the plan's specialists
  full_recall    = share of prompts with every expected skill present
  wrong_loads    = count of forbidden skills that appeared (must be 0)
Thresholds come from the corpus. prompt-forge is always expected (it runs first).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import route  # noqa: E402

CORPUS = ROOT / "gold" / "routing-corpus.json"


def evaluate():
    data = json.loads(CORPUS.read_text(encoding="utf-8"))
    rows = data["prompts"]
    prim = full = 0
    wrong = 0
    misses = []
    total_spec = 0
    for r in rows:
        spec = set(route.plan(r["prompt"])["specialists"])
        total_spec += len(spec)
        expect = r["expect"]
        if expect[0] in spec:
            prim += 1
        else:
            misses.append((r["prompt"], expect, sorted(spec)))
        if all(e in spec for e in expect):
            full += 1
        for f in r.get("forbid", []):
            if f in spec:
                wrong += 1
                misses.append((r["prompt"], "FORBIDDEN:" + f, sorted(spec)))
    n = len(rows)
    return {
        "n": n,
        "primary_recall": round(prim / n, 3),
        "full_recall": round(full / n, 3),
        "wrong_loads": wrong,
        "avg_specialists": round(total_spec / n, 2),
        "misses": misses,
        "thresholds": data["thresholds"],
    }


def main(argv):
    r = evaluate()
    t = r["thresholds"]
    print(f"routing eval: {r['n']} prompts")
    print(f"  primary_recall {r['primary_recall']}  (threshold {t['primary_recall']})")
    print(f"  full_recall    {r['full_recall']}  (threshold {t['full_recall']})")
    print(f"  wrong_loads    {r['wrong_loads']}  (threshold {t['wrong_loads']})")
    print(f"  avg specialists/plan {r['avg_specialists']}")
    if "--verbose" in argv and r["misses"]:
        print("  misses:")
        for p, exp, got in r["misses"]:
            print(f"    {exp} :: {p!r} -> {got}")
    ok = (r["primary_recall"] >= t["primary_recall"] and r["full_recall"] >= t["full_recall"]
          and r["wrong_loads"] <= t["wrong_loads"])
    print("routing eval:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if evaluate()["n"] > 0 else 1)
    sys.exit(main(sys.argv[1:]))
