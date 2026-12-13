#!/usr/bin/env python3
"""One pipeline from a broken idea to a shipped product. Tracks the stage, prints exactly what to run next, checks gates.

  pipeline.py start "<idea, any language, voice transcript ok>" [--mode standard|hackathon] [--hours 48]
  pipeline.py next            print the current stage: goal, agents, commands, gate
  pipeline.py done [STAGE]    check the stage gate and advance (refuses if the gate fails)
  pipeline.py waive "<reason>"  skip the current gate on the user's decision; recorded as a residual risk
  pipeline.py status [--json] all stages with state, waivers, and hackathon time left
  pipeline.py reset

State: .ofa/pipeline.json. Standard mode follows the SKILL.md operating loop with approval gates AG1 to AG3.
Hackathon mode (references/60) timeboxes every stage inside --hours, builds the demo path first, runs quick
gates and cheaper models, and ends with the pitch. Stdlib only. Exit: 0 ok, 1 gate failed, 2 usage.
"""
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefs  # noqa: E402  the user's gate preferences (block, warn, off)
STATE = Path(".ofa") / "pipeline.json"

# id, goal, agents, commands, gate (list of checks), hackathon share of total hours
STAGES = [
    ("intake", "Understand the idea in any language; voice or video becomes text first (references/19).",
     ["prompt-forge", "project-brain"], ["python3 scripts/brain.py index"], [], 0.01),
    ("refine", "Draft a precise brief from the prompt; no questions yet, they come once after research.",
     ["prompt-forge", "brief-diff"], ["write .ofa/brief.md (goal, users, market, stack, deadline, non-goals, success metric)"], ["file:.ofa/brief.md"], 0.02),
    ("research", "Market, competitors, live trends, legal pre-check, design references, keyword gap; then one grill message with every open decision and a recommended answer each (grill-me); answers finalise the brief and are never asked again.",
     ["research-streams", "competitor-radar", "legal-compliance", "seo-playbook", "grill-me"],
     ["/ofa-grill (one message, after research)", "python3 scripts/seo_gap.py <your-url-or-draft> <competitor urls>", "/ofa-live <topic>", "/ofa-legal <scope>"], [], 0.04),
    ("plan", "Plan with previews: architecture, data model, file map with owners, tasks with proving commands, UML (AG2).",
     ["plan-generator", "plan-critic", "docs-master", "diagram-maker"],
     ["python3 scripts/route.py \"<brief>\" --explain", "write .ofa/plan.md", "/ofa-gan (high-impact plans)"], ["file:.ofa/plan.md"], 0.05),
    ("design", "One direction, real font pair, palette, tokens in DESIGN.md, checked against the AI-tell list (AG3).",
     ["design-master", "design-critic"], ["write DESIGN.md (references/28, 59)", "/ofa-design-3 (options)"], ["file:DESIGN.md"], 0.06),
    ("build", "Vertical slices, tests first for money, auth and data; reuse before writing; slop-guard after every write.",
     ["backend-data-master", "design-master", "slop-guard", "dsa-coach", "build-error-resolver"],
     ["python3 scripts/slop_scan.py <changed paths>", "python3 scripts/brain.py sync"], ["slop"], 0.58),
    ("verify", "Release gates G1 to G14 plus the 200-persona swarm; before a public launch, the pre-launch security audit and the privacy and lawsuit-risk check (/ofa-prelaunch); fix S1 and S2, max 3 loops.",
     ["test-swarm", "qa-jury", "security-jury", "qa-perf-a11y-master"],
     ["python3 scripts/swarm.py run http://localhost:PORT --src .", "python3 scripts/merge_reports.py reports/*.json", "/ofa-prelaunch (before a public launch)"], ["slop", "swarm"], 0.14),
    ("deliver", "Ship with evidence: how to run, deploy, env vars, risks, legal advice, handover docs.",
     ["devops-master", "docs-master", "launch-jury"], ["/ofa-ship <version>", "/ofa-doc runbook"], ["file:README.md"], 0.08),
    ("learn", "Record decisions, mistakes and wins so the next project starts smarter.",
     ["project-brain"], ["python3 scripts/brain.py note \"Retro\" --body \"...\"", "python3 scripts/learn.py update"], [], 0.02),
]
HACK_NOTES = {
    "refine": "Hackathon: lock ONE user, ONE problem, ONE wow moment. Write the 60-second demo script now.",
    "research": "Hackathon: 20 minutes max. Two competitors, one sentence each on what you do better. Check the judging criteria.",
    "plan": "Hackathon: the demo path only. Everything off the path is a stub with real-looking data. No microservices.",
    "design": "Hackathon: one anchor concept, one font pair, one signature moment on the demo path.",
    "build": "Hackathon: demo path end to end first, then polish the wow moment, then everything else. Commit every hour.",
    "verify": "Hackathon: swarm quick run (--users 10 --requests 5), slop errors only, fix S1 only unless time is left.",
    "deliver": "Hackathon: deploy a public URL, record a 90-second backup video, README with screenshots, 3-slide pitch (/ofa-launch-jury).",
}


def load():
    if not STATE.is_file():
        raise SystemExit("no pipeline yet; run: pipeline.py start \"<idea>\"")
    return json.loads(STATE.read_text(encoding="utf-8"))


def save(s):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(s, indent=1), encoding="utf-8")


def gate(check):
    if check.startswith("file:"):
        p = Path(check[5:])
        return p.is_file() and p.stat().st_size > 20, f"{p} exists and is not empty"
    if check == "slop":
        r = subprocess.run([sys.executable, str(HERE / "slop_scan.py"), ".", "--fail-on", "error"], capture_output=True, text=True)
        return r.returncode == 0, "slop_scan.py has zero errors" + ("" if r.returncode == 0 else ": " + r.stdout.strip().splitlines()[-1])
    if check == "swarm":
        p = Path("reports/verify-test-swarm.json")
        if not p.is_file():
            return False, "run swarm.py first (reports/verify-test-swarm.json missing)"
        return json.loads(p.read_text(encoding="utf-8")).get("status") == "done", "swarm has no open S1 or S2"
    return False, f"unknown gate {check}"


def deadlines(s):
    if s["mode"] != "hackathon":
        return {}
    t = dt.datetime.fromisoformat(s["started"])
    out = {}
    for sid, *_rest, share in STAGES:
        t += dt.timedelta(hours=s["hours"] * share)
        out[sid] = t
    return out


def show(s):
    i = s["stage"]
    if i >= len(STAGES):
        print("pipeline complete. Start the next project with pipeline.py start, or reset.")
        return
    sid, goal, agents, cmds, gates, _ = STAGES[i]
    print(f"Stage {i + 1}/{len(STAGES)}: {sid.upper()}  ({s['mode']} mode)")
    print(f"Goal: {goal}")
    if s["mode"] == "hackathon":
        if sid in HACK_NOTES:
            print(HACK_NOTES[sid])
        due = deadlines(s)[sid]
        left = due - dt.datetime.now()
        print(f"Timebox ends {due:%a %H:%M} ({max(0, int(left.total_seconds() // 60))} min left)")
    print("Agents: " + ", ".join(agents))
    print("Run:")
    for c in cmds:
        # absolute path, so the command works from the user's project folder, not only from the skill folder
        print("  " + c.replace("python3 scripts/", f'python3 "{HERE}"/'))
    print("Gate: " + (", ".join(gate(g)[1] for g in gates) if gates else "user confirms") + "\nThen: pipeline.py done")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    if cmd == "start":
        idea = " ".join(a for i, a in enumerate(rest) if not a.startswith("--") and (i == 0 or rest[i - 1] not in ("--mode", "--hours")))
        mode = rest[rest.index("--mode") + 1] if "--mode" in rest else "standard"
        if not idea or mode not in ("standard", "hackathon"):
            print(__doc__, file=sys.stderr)
            return 2
        hours = float(rest[rest.index("--hours") + 1]) if "--hours" in rest else 48.0
        s = {"idea": idea, "mode": mode, "hours": hours, "started": dt.datetime.now().isoformat(timespec="minutes"), "stage": 0, "log": []}
        save(s)
        Path(".ofa/idea.txt").write_text(idea + "\n", encoding="utf-8")
        show(s)
        return 0
    if cmd == "reset":
        if STATE.is_file():
            STATE.unlink()
        print("pipeline reset")
        return 0
    s = load()
    if cmd == "next":
        show(s)
        return 0
    if cmd == "status":
        due = deadlines(s)
        rows = [{"stage": sid, "state": "done" if i < s["stage"] else ("current" if i == s["stage"] else "todo"),
                 "due": due[sid].strftime("%a %H:%M") if sid in due else ""} for i, (sid, *_r) in enumerate(STAGES)]
        if "--json" in rest:
            print(json.dumps({"mode": s["mode"], "idea": s["idea"], "stages": rows, "waivers": s.get("waivers", [])}, indent=1))
        else:
            print(f"{s['mode']} | {s['idea'][:70]}")
            for r in rows:
                print(f"  [{'x' if r['state'] == 'done' else '>' if r['state'] == 'current' else ' '}] {r['stage']:9} {r['due']}")
            for w in s.get("waivers", []):
                print(f"  waived {w['stage']}: {w['reason']}")
        return 0
    if cmd == "done":
        if s["stage"] >= len(STAGES):
            print("pipeline already complete")
            return 0
        sid, _g, _a, _c, gates, _ = STAGES[s["stage"]]
        if rest and rest[0] != sid:
            print(f"current stage is {sid}, not {rest[0]}", file=sys.stderr)
            return 2
        p = prefs.effective()
        results = [(g, *gate(g)) for g in gates]
        fails = [msg for g, ok, msg in results if not ok and prefs.gate_mode(g, p, sid) == "block"]
        relaxed = [(g, msg) for g, ok, msg in results if not ok and prefs.gate_mode(g, p, sid) != "block"]
        if not fails and relaxed:
            # the user chose warn or off for these gates; record them as residual risks so delivery stays honest
            at = dt.datetime.now().isoformat(timespec="minutes")
            for g, msg in relaxed:
                mode = prefs.gate_mode(g, p, sid)
                s.setdefault("waivers", []).append({"stage": sid, "reason": f"user preference gates={mode}: {msg}", "at": at})
                if mode == "warn":
                    print(f"warning ({sid}, not blocking by user preference): {msg}")
        if fails:
            print(f"gate failed for {sid}:\n  " + "\n  ".join(fails))
            # the user decides what happens after a failed gate; the agent must not pick an option on its own
            print("DECISION NEEDED (ask the user, recommended first):\n"
                  "  1. Fix it and re-run this gate (recommended)\n"
                  f"  2. Skip this gate: pipeline.py waive \"<reason>\" (listed as a residual risk at delivery)\n"
                  "  3. Stop here and keep the work as it is")
            return 1
        s["log"].append({"stage": sid, "at": dt.datetime.now().isoformat(timespec="minutes")})
        s["stage"] += 1
        save(s)
        show(s)
        return 0
    if cmd == "waive":
        if s["stage"] >= len(STAGES):
            print("pipeline already complete")
            return 0
        reason = " ".join(rest).strip()
        if not reason:
            print("waive needs the user's reason: pipeline.py waive \"<reason>\"", file=sys.stderr)
            return 2
        sid = STAGES[s["stage"]][0]
        at = dt.datetime.now().isoformat(timespec="minutes")
        s.setdefault("waivers", []).append({"stage": sid, "reason": reason, "at": at})
        s["log"].append({"stage": sid, "at": at, "waived": reason})
        s["stage"] += 1
        save(s)
        print(f"{sid} gate waived: {reason}")
        show(s)
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
