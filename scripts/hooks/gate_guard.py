#!/usr/bin/env python3
"""PreToolUse (Bash) hook: stop a ship/deploy command when the release gates are not recorded green.

The pipeline records gate results in .ofa/gates.json, e.g. {"G5": "pass", "G11": "pass"}.
When a Bash command looks like a production deploy/publish, this hook requires the SHIP_GATES
(G5 security, G8 responsive, G11 observability/rollback, G16 usability) to be "pass". If the
ledger is missing or a gate is not green, it exits 2 and asks for the gate run first. Fails open.

Self-test: gate_guard.py --selftest
"""
import json
import os
import re
import sys

SHIP_GATES = ["G5", "G8", "G11", "G16"]
DEPLOY_RE = re.compile(
    r"\b(vercel\s+(deploy|--prod)|netlify\s+deploy\s+--prod|npm\s+publish|git\s+push\s+\S*\b(prod|production|main|release)\b"
    r"|wrangler\s+deploy|firebase\s+deploy|flyctl?\s+deploy|docker\s+push\b.*\b(prod|latest)\b|rsync\b.*\bprod\b)", re.I)


def gates_state(project_dir):
    p = os.path.join(project_dir or ".", ".ofa", "gates.json")
    try:
        with open(p, encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return None


def evaluate(event):
    if event.get("tool_name") != "Bash":
        return None
    cmd = (event.get("tool_input") or {}).get("command", "")
    if not DEPLOY_RE.search(cmd):
        return None
    state = gates_state(event.get("cwd") or event.get("project_dir") or ".")
    if state is None:
        return "no gate ledger (.ofa/gates.json) found; run the release gates before deploying"
    missing = [g for g in SHIP_GATES if state.get(g) != "pass"]
    if missing:
        return f"release gates not green: {', '.join(missing)}"
    return None


def main():
    try:
        event = json.load(sys.stdin)
    except Exception:
        return 0
    reason = evaluate(event)
    if reason:
        print(f"BLOCKED by one-for-all gate hook: {reason}. "
              "Run the gate wave (security, responsive, observability, usability), write .ofa/gates.json, then deploy.",
              file=sys.stderr)
        return 2
    return 0


def _selftest():
    import tempfile
    ok = True
    # no ledger -> block a prod deploy
    ev = {"tool_name": "Bash", "tool_input": {"command": "vercel --prod"}, "cwd": "/nonexistent"}
    ok &= evaluate(ev) is not None
    # non-deploy command -> allow
    ev2 = {"tool_name": "Bash", "tool_input": {"command": "npm test"}}
    ok &= evaluate(ev2) is None
    # green ledger -> allow
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, ".ofa"))
        json.dump({g: "pass" for g in SHIP_GATES}, open(os.path.join(d, ".ofa", "gates.json"), "w"))
        ev3 = {"tool_name": "Bash", "tool_input": {"command": "npm publish"}, "cwd": d}
        ok &= evaluate(ev3) is None
        # one gate red -> block
        json.dump({"G5": "pass", "G8": "pass", "G11": "fail", "G16": "pass"},
                  open(os.path.join(d, ".ofa", "gates.json"), "w"))
        ok &= evaluate(ev3) is not None
    print("gate_guard selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(_selftest() if "--selftest" in sys.argv else main())
