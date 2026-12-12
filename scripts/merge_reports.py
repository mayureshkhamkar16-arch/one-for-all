#!/usr/bin/env python3
"""Merge specialist-agent reports into one verdict (stdlib only).

  merge_reports.py reports/*.json [--stage NAME] [--json] [--fail-on S1|S2|never]

Input: JSON files in the agent-report schema (references/14-orchestration-flow.md OF-03).
Checks: schema shape, blockers (open S1/S2 unless waived; status blocked), failed gates, duplicate findings across agents,
conflicting decisions ("topic: value" with different values), `needs` addressed to an agent that did not report,
UNVERIFIED/REPORTED claims, collected skill_patches.
Exit: 0 clean · 1 blocking (per --fail-on, default S2; gate fail or blocked agent always blocks) · 2 usage/invalid input.
"""
import json
import os
import re
import sys

SEV = {"S1": 1, "S2": 2, "S3": 3, "S4": 4}
STATUS = {"done", "partial", "blocked"}
FSTATUS = {"open", "fixed", "waived"}
GATE = {"pass", "fail", "n/a"}


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def validate(r, name):
    errs = []
    if not isinstance(r, dict):
        return [f"{name}: report must be an object"]
    for k in ("agent", "stage", "status"):
        if not isinstance(r.get(k), str) or not r.get(k):
            errs.append(f"{name}: missing '{k}'")
    if r.get("status") not in STATUS:
        errs.append(f"{name}: status must be one of {sorted(STATUS)}")
    for i, f in enumerate(r.get("findings", []) or []):
        if not isinstance(f, dict):
            errs.append(f"{name}: findings[{i}] must be an object")
            continue
        if f.get("severity") not in SEV:
            errs.append(f"{name}: findings[{i}].severity must be S1..S4")
        if f.get("status", "open") not in FSTATUS:
            errs.append(f"{name}: findings[{i}].status must be one of {sorted(FSTATUS)}")
        if not f.get("title"):
            errs.append(f"{name}: findings[{i}].title required")
    for g, v in (r.get("gates") or {}).items():
        if v not in GATE:
            errs.append(f"{name}: gates.{g} must be pass|fail|n/a")
    return errs


def merge(reports, stage=None, fail_on="S2"):
    reps = [r for r in reports if stage is None or r.get("stage") == stage]
    agents = {r["agent"] for r in reps}
    out = {"stage": stage, "agents": [], "findings": [], "blockers": [], "gate_failures": [], "duplicates": [],
           "conflicts": [], "unmet_needs": [], "weak_claims": [], "skill_patches": [], "not_executed": []}
    seen = {}
    decisions = {}
    thresh = SEV.get(fail_on, 0) if fail_on != "never" else 0
    for r in reps:
        a = r["agent"]
        out["agents"].append({"agent": a, "stage": r["stage"], "status": r["status"], "summary": r.get("summary", "")})
        if r["status"] == "blocked":
            out["blockers"].append({"agent": a, "why": "agent reported blocked", "needs": r.get("needs", [])})
        if r["status"] == "partial":
            out["not_executed"].append({"agent": a, "why": "partial result - gaps must appear in final delivery"})
        for f in r.get("findings", []) or []:
            item = dict(f, agent=a)
            out["findings"].append(item)
            key = norm(f.get("title")) + "|" + norm(f.get("evidence", ""))[:40]
            if key in seen and seen[key] != a:
                out["duplicates"].append({"title": f.get("title"), "agents": [seen[key], a]})
            seen.setdefault(key, a)
            if f.get("status", "open") == "open" and thresh and SEV[f["severity"]] <= thresh:
                out["blockers"].append({"agent": a, "finding": f.get("id") or f.get("title"), "severity": f["severity"], "title": f["title"]})
        for g, v in (r.get("gates") or {}).items():
            if v == "fail":
                out["gate_failures"].append({"agent": a, "gate": g})
        for d in r.get("decisions", []) or []:
            if ":" in d:
                topic, val = (x.strip() for x in d.split(":", 1))
                decisions.setdefault(norm(topic), []).append((a, val))
        for n in r.get("needs", []) or []:
            m = re.match(r"\s*([\w-]+)\s*:", n)
            if m and m.group(1) not in agents and m.group(1) != "user":
                out["unmet_needs"].append({"from": a, "to": m.group(1), "need": n})
        for s in r.get("sources", []) or []:
            if s.get("tag") in ("UNVERIFIED", "REPORTED"):
                out["weak_claims"].append({"agent": a, "claim": s.get("claim"), "tag": s.get("tag")})
        for p in r.get("skill_patches", []) or []:
            out["skill_patches"].append(dict(p, agent=a))
        for t in (r.get("tests") or {}).get("failed", []) if isinstance((r.get("tests") or {}).get("failed"), list) else []:
            out["blockers"].append({"agent": a, "why": f"failing test {t}"})
        if isinstance((r.get("tests") or {}).get("failed"), int) and r["tests"]["failed"] > 0:
            out["blockers"].append({"agent": a, "why": f"{r['tests']['failed']} failing test(s)"})
    for topic, vals in decisions.items():
        if len({v.lower() for _, v in vals}) > 1:
            out["conflicts"].append({"topic": topic, "positions": [{"agent": a, "value": v} for a, v in vals],
                                     "resolve_with": "UC-06 priority: security > legal > correctness > a11y > perf > UX > aesthetics"})
    out["findings"].sort(key=lambda f: (SEV.get(f["severity"], 9), f.get("agent", "")))
    # the user's preferences decide whether a failed gate or open finding blocks (prefs.py); default is block
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import prefs
    p = prefs.effective()
    out["relaxed"] = [dict(g, mode=prefs.gate_mode(g["gate"], p, stage)) for g in out["gate_failures"]
                      if prefs.gate_mode(g["gate"], p, stage) != "block"]
    out["gate_failures"] = [g for g in out["gate_failures"] if prefs.gate_mode(g["gate"], p, stage) == "block"]
    if out["blockers"] and prefs.gate_mode("findings", p, stage) != "block":
        out["relaxed"] += [dict(b, mode=prefs.gate_mode("findings", p, stage)) for b in out["blockers"]]
        out["blockers"] = []
    out["blocking"] = bool(out["blockers"] or out["gate_failures"])
    return out


def render(m):
    L = [f"STAGE {m['stage'] or '(all)'} - agents: " + ", ".join(f"{a['agent']}[{a['status']}]" for a in m["agents"])]
    L.append(f"VERDICT: {'BLOCKED' if m['blocking'] else 'CLEAR'}")
    for b in m["blockers"]:
        L.append("  BLOCKER " + json.dumps(b, ensure_ascii=False))
    for g in m["gate_failures"]:
        L.append(f"  GATE FAIL {g['gate']} ({g['agent']})")
    for g in m.get("relaxed", []):
        L.append(f"  NOT BLOCKING by user preference ({g['mode']}): {g.get('gate') or g.get('title') or g.get('why')} ({g['agent']})")
    open_f = [f for f in m["findings"] if f.get("status", "open") == "open"]
    L.append(f"FINDINGS open={len(open_f)} total={len(m['findings'])}")
    for f in open_f[:40]:
        L.append(f"  [{f['severity']}] {f.get('id', '')} {f['title']} ({f['agent']})")
    for key, label in (("duplicates", "DUPLICATE"), ("conflicts", "CONFLICT"), ("unmet_needs", "UNMET NEED"),
                       ("weak_claims", "WEAK CLAIM"), ("skill_patches", "SKILL PATCH"), ("not_executed", "PARTIAL")):
        for x in m[key]:
            L.append(f"  {label} " + json.dumps(x, ensure_ascii=False))
    return "\n".join(L)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    files, stage, as_json, fail_on = [], None, False, "S2"
    i = 0
    try:
        while i < len(argv):
            a = argv[i]
            if a == "--stage":
                stage = argv[i + 1]; i += 1
            elif a == "--json":
                as_json = True
            elif a == "--fail-on":
                fail_on = argv[i + 1]; i += 1
                if fail_on not in ("S1", "S2", "S3", "S4", "never"):
                    raise ValueError("--fail-on must be S1|S2|S3|S4|never")
            elif a.startswith("--"):
                raise ValueError(f"unknown option {a}")
            else:
                files.append(a)
            i += 1
    except (IndexError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if not files:
        print("error: no report files", file=sys.stderr)
        return 2
    reports, errs = [], []
    for f in files:
        try:
            with open(f, encoding="utf-8") as fh:
                r = json.load(fh)
        except (OSError, ValueError) as e:
            errs.append(f"{f}: cannot read JSON ({e})")
            continue
        e = validate(r, f)
        errs.extend(e)
        if not e:
            reports.append(r)
    if errs:
        print("\n".join("invalid: " + e for e in errs), file=sys.stderr)
        return 2
    m = merge(reports, stage, fail_on)
    print(json.dumps(m, indent=2, ensure_ascii=False) if as_json else render(m))
    return 1 if m["blocking"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
