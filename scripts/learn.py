#!/usr/bin/env python3
"""Adaptive profile: learn what the user actually does, tune defaults.

Reads `.ofa/receipts.jsonl` (append-only audit trail) and writes
`.ofa/profile.json` with:

  - commands: slash commands used, with counts
  - agents: specialist agents invoked, with counts
  - modes: tone the user keeps falling back to (adhd, caveman, ponytail, impeccable)
  - stacks: the stacks worked on (node, next, python, go, rust, ...)
  - models: XL/L/M/S picks and their hit rates
  - hours: when the user works (local-hour histogram)

On session start, the hook prints the top three nudges inferred from the
profile. Users opt in; the file is local to the project and never phones home.

Standard library only. No arguments means "update profile and show it".

Commands:
  update         # re-scan receipts, rewrite profile.json
  show           # print the profile summary
  suggest        # print the top 3 nudges based on profile
  reset          # delete the profile
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(os.environ.get("OFA_WORK_DIR", ".ofa"))
RECEIPTS = ROOT / "receipts.jsonl"
PROFILE = ROOT / "profile.json"


def _load_receipts() -> list[dict]:
    if not RECEIPTS.exists():
        return []
    rows: list[dict] = []
    for line in RECEIPTS.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def _build(rows: list[dict]) -> dict:
    cmds: Counter[str] = Counter()
    agents: Counter[str] = Counter()
    modes: Counter[str] = Counter()
    stacks: Counter[str] = Counter()
    models: Counter[str] = Counter()
    hours: Counter[int] = Counter()
    gates: Counter[str] = Counter()
    for r in rows:
        if c := r.get("command"):
            cmds[c] += 1
        if a := r.get("agent"):
            agents[a] += 1
        if m := r.get("mode"):
            modes[m] += 1
        if s := r.get("stack"):
            stacks[s] += 1
        if mod := r.get("model_class"):
            models[mod] += 1
        if g := r.get("gate"):
            gates[g] += 1
        if ts := r.get("ts"):
            try:
                hours[dt.datetime.fromisoformat(ts).hour] += 1
            except (TypeError, ValueError):
                pass
    return {
        "updated_at": dt.datetime.now().isoformat(timespec="seconds"),
        "receipt_count": len(rows),
        "top_commands": cmds.most_common(10),
        "top_agents": agents.most_common(10),
        "preferred_modes": modes.most_common(4),
        "stacks": stacks.most_common(),
        "model_mix": models.most_common(),
        "peak_hours": sorted(hours.most_common(3), key=lambda x: -x[1]),
        "gate_failures": gates.most_common(10),
    }


def _write(profile: dict) -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    PROFILE.write_text(json.dumps(profile, indent=2) + "\n", encoding="utf-8")


def _show(profile: dict) -> int:
    print(f"=== .ofa profile (updated {profile.get('updated_at')}) ===")
    print(f"receipts analyzed: {profile.get('receipt_count', 0)}")
    for key in ("top_commands", "top_agents", "preferred_modes", "stacks", "model_mix", "gate_failures"):
        rows = profile.get(key) or []
        if not rows:
            continue
        print(f"\n{key}:")
        for k, v in rows[:5]:
            print(f"  {k:<28} {v}")
    hours = profile.get("peak_hours") or []
    if hours:
        print("\npeak_hours:")
        for h, v in hours:
            print(f"  {int(h):02d}:00  {v}")
    return 0


def _suggest(profile: dict) -> int:
    nudges: list[str] = []
    cmds = dict(profile.get("top_commands") or [])
    agents = dict(profile.get("top_agents") or [])
    modes = dict(profile.get("preferred_modes") or [])
    models = dict(profile.get("model_mix") or [])
    gates = dict(profile.get("gate_failures") or [])

    if cmds.get("ofa-build", 0) >= 3 and cmds.get("ofa-audit", 0) == 0:
        nudges.append("build-heavy and never audited; try /ofa-audit before the next ship")
    if cmds.get("ofa-ship", 0) >= 2 and cmds.get("ofa-gan", 0) == 0:
        nudges.append("shipping without GAN plan review; /ofa-gan on the next migration")
    if agents.get("plan-critic") and agents.get("plan-evaluator", 0) == 0:
        nudges.append("plans get critiqued but never scored; run /ofa-gan end to end")
    if modes and sum(modes.values()) >= 10:
        top_mode = max(modes, key=modes.get)
        if top_mode != "adhd":
            nudges.append(f"{top_mode} mode wins {modes[top_mode]} runs; pin it as default")
    if models.get("XL", 0) >= 20 and models.get("M", 0) == 0:
        nudges.append("every call is XL; M-tier handles most rubric work and cuts tokens")
    if gates.get("G13-security"):
        nudges.append(f"security gate failed {gates['G13-security']}x; load references/09-security.md")
    if profile.get("receipt_count", 0) >= 50 and cmds.get("ofa-diagram", 0) == 0:
        nudges.append("fifty runs with no diagrams; one HLD diagram unblocks your next doc")

    if not nudges:
        print("[OFA] no nudges yet; build up more receipts, then re-run `learn suggest`")
        return 0
    print("[OFA] top nudges from your usage:")
    for i, n in enumerate(nudges[:3], 1):
        print(f"  {i}. {n}")
    return 0


def _reset() -> int:
    if PROFILE.exists():
        PROFILE.unlink()
        print(f"[OFA] removed {PROFILE}")
    else:
        print("[OFA] no profile to reset")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd")
    sp.add_parser("update")
    sp.add_parser("show")
    sp.add_parser("suggest")
    sp.add_parser("reset")
    args = ap.parse_args()
    cmd = args.cmd or "update"
    if cmd == "reset":
        return _reset()
    rows = _load_receipts()
    profile = _build(rows)
    _write(profile)
    if cmd in ("update", "show"):
        return _show(profile)
    if cmd == "suggest":
        return _suggest(profile)
    return 0


if __name__ == "__main__":
    sys.exit(main())
