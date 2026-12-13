#!/usr/bin/env python3
"""Your way wins: user preferences that change how one-for-all works. No preference means the normal path.

  prefs.py show                       effective settings (defaults, then ~/.ofa/prefs.json, then .ofa/prefs.json)
  prefs.py get <key>
  prefs.py set <key> <value> [--global]
  prefs.py unset <key> [--global]
  prefs.py reset [--global]           back to the normal path
  prefs.py preset vibe|daily|team [--global]   ready-made ways of working (team: commit .ofa/prefs.json)
  prefs.py note "<rule>" [--global]   a standing instruction every agent follows ("always use Tailwind")
  prefs.py from-text "<words>" [--global]   turn plain words ("no gates", "skip tests") into settings
  prefs.py gate <id>                  print block, warn or off for one gate (used by pipeline.py and merge_reports.py)
  prefs.py hook                       UserPromptSubmit hook: saves preferences the prompt states, prints active ones
  prefs.py --selftest

Keys: gates (block|warn|off), gate.<id> (block|warn|off, overrides gates for one gate or stage),
juries (on|off), approvals (ask|auto), suggest (ask|show|off), tests (required|optional),
skip (comma list of pipeline stages), safety (on|off: destructive-command and secret guards).
Stdlib only. Exit: 0 ok, 1 selftest failed, 2 usage.
"""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
DEFAULTS = {"gates": "block", "juries": "on", "approvals": "ask", "suggest": "ask",
            "tests": "required", "skip": [], "safety": "on", "notes": []}
CHOICES = {"gates": {"block", "warn", "off"}, "juries": {"on", "off"}, "approvals": {"ask", "auto"},
           "suggest": {"ask", "show", "off"}, "tests": {"required", "optional"}, "safety": {"on", "off"}}
STAGES = {"intake", "refine", "research", "plan", "design", "build", "verify", "deliver", "learn"}

# ready-made ways of working; the normal path (no preset) is the auto pipeline plus the skill picker
PRESETS = {
    "vibe": {"suggest": "show", "approvals": "auto"},  # one-shot builders: no questions, gates and safety stay on
    "daily": {"suggest": "ask", "juries": "off"},  # developers in a daily loop: pick skills, skip the slow juries
    "team": {"suggest": "ask", "gates": "block", "tests": "required", "juries": "on", "approvals": "ask"},  # commit .ofa/prefs.json
}

# phrase -> settings; checked in order, every match applies. Kept specific so normal task text rarely matches.
PHRASES = [
    (r"\b(normal|default) (path|mode|flow)\b|\breset (my |all )?(prefs|preferences|settings)\b|\bgates? (back )?on\b", "reset"),
    (r"\bvibe (coding )?mode\b", PRESETS["vibe"]),
    (r"\b(daily|pro|developer) mode\b", PRESETS["daily"]),
    (r"\bteam mode\b", PRESETS["team"]),
    (r"\b(no|skip|without|disable|turn off|ignore)( all| the| any)? (hard |quality |release )?gates?\b|\bgates? off\b", {"gates": "off"}),
    (r"\bgates? (as |to )?warn(ings?)?( only)?\b|\b(just|only) warn\b|\bwarn,? (don.?t|do not) block\b", {"gates": "warn"}),
    (r"\b(no|skip|without|disable) (the )?(jury|juries)\b|\bjur(y|ies) off\b", {"juries": "off"}),
    (r"\b(don.?t|do not|never) ask (me )?(for )?(approval|permission|confirmation)s?\b|\bauto.?approve\b|\bno approvals?\b", {"approvals": "auto"}),
    (r"\b(no|stop|disable)( skill)? suggestions?\b|\bstop suggesting\b|\bsuggestions? off\b", {"suggest": "off"}),
    (r"\b(just |only )?show (me )?(the )?(skill )?suggestions\b|\bdon.?t ask which skill\b", {"suggest": "show"}),
    (r"\bask (me )?which skills?\b|\bsuggestions? on\b", {"suggest": "ask"}),
    (r"\b(skip|no|without) (the )?(unit )?tests\b|\btests? (are )?optional\b", {"tests": "optional"}),
    (r"\btests? (are )?required\b|\balways (write|run) tests\b", {"tests": "required"}),
]
SKIP_RE = re.compile(r"\bskip (the )?(" + "|".join(sorted(STAGES)) + r") (stage|step|phase)\b")


def home_file():
    return Path(os.environ.get("OFA_PREFS_HOME") or Path.home() / ".ofa") / "prefs.json"


def project_file():
    return Path(".ofa") / "prefs.json"


def read(p):
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def write(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1, sort_keys=True), encoding="utf-8")
    tmp.replace(p)  # atomic, so a crash never leaves half a file


def effective():
    out = json.loads(json.dumps(DEFAULTS))
    for layer in (read(home_file()), read(project_file())):
        for k, v in layer.items():
            if k == "notes":
                out["notes"] = out["notes"] + [n for n in v if n not in out["notes"]]
            else:
                out[k] = v
    return out


def validate(key, value):
    if key in CHOICES:
        if value not in CHOICES[key]:
            raise ValueError(f"{key} must be one of {sorted(CHOICES[key])}")
        return value
    if key.startswith("gate."):
        if value not in CHOICES["gates"]:
            raise ValueError("gate.<id> must be block, warn or off")
        return value
    if key == "skip":
        items = [s.strip() for s in (value if isinstance(value, list) else str(value).split(",")) if s.strip()]
        bad = [s for s in items if s not in STAGES]
        if bad:
            raise ValueError(f"unknown stages {bad}; stages are {sorted(STAGES)}")
        return items
    raise ValueError(f"unknown key {key}")


def gate_mode(gid, prefs=None, stage=None):
    """block, warn or off for one gate; a gate's own setting beats its stage's, which beats the global one."""
    p = prefs or effective()
    gid = gid.lower()
    if gid in p.get("skip", []) or (stage and stage in p.get("skip", [])):
        return "off"
    if "gate." + gid in p:
        return p["gate." + gid]
    if stage and "gate." + stage in p:
        return p["gate." + stage]
    return p.get("gates", "block")


def parse(text):
    """Settings a sentence asks for. 'reset' wins over everything else in the same sentence."""
    low = text.lower()
    changes = {}
    for pat, what in PHRASES:
        if re.search(pat, low):
            if what == "reset":
                return "reset"
            changes.update(what)
    skips = sorted({m.group(2) for m in SKIP_RE.finditer(low)})
    if skips:
        changes["skip"] = skips
    return changes


def apply(changes, glob=False):
    target = home_file() if glob else project_file()
    if changes == "reset":
        if target.is_file():
            target.unlink()
        return "reset"
    data = read(target)
    for k, v in changes.items():
        if k == "skip":
            v = sorted(set(data.get("skip", [])) | set(v))
        data[k] = validate(k, v)
    write(target, data)
    return changes


def active_lines(p=None):
    p = p or effective()
    lines = [f"{k}={p[k]}" for k in DEFAULTS if k not in ("skip", "notes") and p[k] != DEFAULTS[k]]
    lines += [f"{k}={v}" for k, v in p.items() if k.startswith("gate.")]
    if p.get("skip"):
        lines.append("skip=" + ",".join(p["skip"]))
    return lines


def hook():
    try:
        prompt = json.load(sys.stdin).get("prompt", "")
    except (ValueError, AttributeError):
        prompt = ""
    if prompt.lstrip().startswith("/"):
        prompt = ""
    changes = parse(prompt) if prompt else {}
    if changes:
        apply(changes)
        said = "normal path restored (all preferences cleared)" if changes == "reset" else \
            ", ".join(f"{k}={v}" for k, v in changes.items())
        print(f"[OFA prefs] Saved from the user's words: {said}. Confirm this to the user in one line; "
              "they can say 'normal path' to undo.")
    p = effective()
    act = active_lines(p)
    if act or p["notes"]:
        print("[OFA prefs] The user's way wins over defaults. Active: " + ("; ".join(act) or "none")
              + ("" if not p["notes"] else ". Standing rules: " + " | ".join(p["notes"])) + ".")
    return 0


def selftest():
    with tempfile.TemporaryDirectory() as d:
        os.environ["OFA_PREFS_HOME"] = os.path.join(d, "home")
        cwd = os.getcwd()
        os.chdir(d)
        try:
            assert effective()["gates"] == "block" and gate_mode("verify") == "block"
            assert parse("build me a todo app") == {}
            assert parse("build it with no gates please") == {"gates": "off"}
            assert parse("just warn, don't block") == {"gates": "warn"}
            assert parse("skip the research stage and skip tests") == {"tests": "optional", "skip": ["research"]}
            assert parse("go back to the normal path") == "reset"
            assert parse("vibe mode, I just want the app") == {"suggest": "show", "approvals": "auto"}
            assert parse("switch to team mode")["tests"] == "required"
            apply({"gates": "warn"})
            assert gate_mode("slop") == "warn"
            apply({"gate.verify": "block"})
            assert gate_mode("verify") == "block" and gate_mode("build") == "warn"
            assert gate_mode("slop", stage="verify") == "block" and gate_mode("slop", stage="build") == "warn"
            apply({"skip": ["design"]})
            assert gate_mode("design") == "off"
            apply({"juries": "off"}, glob=True)
            assert effective()["juries"] == "off" and effective()["gates"] == "warn"  # project layer over global
            try:
                apply({"gates": "maybe"})
                raise AssertionError("bad value accepted")
            except ValueError:
                pass
            apply("reset")
            assert effective()["gates"] == "block" and effective()["juries"] == "off"  # global kept
        finally:
            os.chdir(cwd)
    print("prefs selftest: PASS")
    return 0


def main(argv):
    glob = "--global" in argv
    args = [a for a in argv if a != "--global"]
    if not args or args[0] == "show":
        print(json.dumps(effective(), indent=1, sort_keys=True))
        return 0
    cmd, rest = args[0], args[1:]
    try:
        if cmd == "--selftest":
            return selftest()
        if cmd == "hook":
            return hook()
        if cmd == "get" and rest:
            v = effective().get(rest[0], gate_mode(rest[0][5:]) if rest[0].startswith("gate.") else None)
            print(json.dumps(v) if isinstance(v, list) else v)
            return 0
        if cmd == "gate" and rest:
            print(gate_mode(rest[0]))
            return 0
        if cmd == "set" and len(rest) >= 2:
            apply({rest[0]: " ".join(rest[1:]) if rest[0] != "skip" else rest[1]}, glob)
            print(f"{rest[0]} set")
            return 0
        if cmd == "unset" and rest:
            target = home_file() if glob else project_file()
            data = read(target)
            data.pop(rest[0], None)
            write(target, data)
            print(f"{rest[0]} unset")
            return 0
        if cmd == "reset":
            apply("reset", glob)
            print("normal path restored")
            return 0
        if cmd == "preset" and rest and rest[0] in PRESETS:
            apply(dict(PRESETS[rest[0]]), glob)
            print(f"preset {rest[0]} applied: {json.dumps(PRESETS[rest[0]])}")
            return 0
        if cmd == "note" and rest:
            target = home_file() if glob else project_file()
            data = read(target)
            note = " ".join(rest).strip()
            data["notes"] = [n for n in data.get("notes", []) if n != note] + [note]
            write(target, data)
            print("standing rule saved")
            return 0
        if cmd == "from-text" and rest:
            changes = parse(" ".join(rest))
            if not changes:
                print("no preference found in those words")
                return 0
            apply(changes, glob)
            print("saved: " + ("normal path restored" if changes == "reset" else json.dumps(changes)))
            return 0
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main(sys.argv[1:]))
