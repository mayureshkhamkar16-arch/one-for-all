#!/usr/bin/env python3
"""Token economy: cut what the model READS, never what the user GETS (references/56).

  token_saver.py detect [--home DIR] [--project DIR] [--json]
  token_saver.py squeeze [FILE|-] [--max-lines 200] [--json-items 3] [--stats] [--raw-dir .ofa/raw] [--no-raw]
  token_saver.py plan [--json]

detect   find installed external savers (caveman, ponytail, i-have-adhd, headroom) and say which bundled
         style OFA uses when one is missing.
squeeze  compress tool output before it enters context: dedupe repeats, fold look-alike runs, trim long
         JSON arrays and strings, cap length. Error, warning and security lines are always kept verbatim.
         Never worse than raw (returns the input when squeezing would not shrink it); nothing hidden (the
         full output is saved under --raw-dir and the squeezed view ends with its path).
plan     print the stage-to-style map: compressed for internal work, full quality for deliverables.
Stdlib only. Exit: 0 ok, 2 usage error.
"""
import hashlib
import json
import os
import re
import shutil
import sys

SAVERS = {
    "caveman": "terse internal notes, status lines",
    "ponytail": "smallest complete code change, diff-only review",
    "i-have-adhd": "answer-first reply shape",
    "headroom": "context-window budgeting",
    "rtk": "shell output compression hook (Rust binary, rtk-ai/rtk)",
}
BUNDLED = {"caveman": "references/24 caveman", "ponytail": "references/24 ponytail",
           "i-have-adhd": "references/24 ADHD", "headroom": "references/56 squeeze + budgets", "rtk": "token_saver.py squeeze"}

KEEP_RX = re.compile(r"error|fail|exception|traceback|warn|denied|refused|fatal|panic|critical|"
                     r"vulnerab|cve-|\bs1\b|\bs2\b|assert|segfault|timeout|not found|undefined", re.I)
NUM_RX = re.compile(r"\d+")

# Deliverables are listed so the plan can say, explicitly, that they are never compressed.
PLAN = [
    ("intake, refine, research notes", "compressed", "caveman density; sources kept"),
    ("tool output entering context", "compressed", "squeeze; errors verbatim"),
    ("agent-to-agent handoffs", "compressed", "JSON report of references/14 OF-03 only"),
    ("plans and specs shown for approval", "full", "user decides on these"),
    ("source code and tests", "full", "ponytail: smallest complete change, never truncated"),
    ("legal advice and policy text", "full", "never compressed"),
    ("security findings", "full", "never compressed"),
    ("public copy, README, docs", "full", "impeccable pass"),
    ("final delivery message", "full", "ADHD shape, nothing omitted that the user needs"),
]


def _skill_dirs(home, project):
    claude = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(home, ".claude")
    roots = [os.path.join(claude, "skills"), os.path.join(claude, "plugins"),
             os.path.join(project, ".claude", "skills")]
    for root in roots:
        if not os.path.isdir(root):
            continue
        for dirpath, dirnames, _ in os.walk(root):
            # Plugin caches nest deeply; three levels is enough to see skill folder names.
            if dirpath[len(root):].count(os.sep) >= 3:
                dirnames[:] = []
            for d in dirnames:
                yield d.lower()


def detect(home, project):
    names = set(_skill_dirs(home, project))
    out = []
    for saver, role in SAVERS.items():
        found = any(saver == n or n.endswith(":" + saver) or n.startswith(saver) for n in names) or \
            (saver == "rtk" and bool(shutil.which("rtk")))
        out.append({"saver": saver, "role": role, "installed": found,
                    "uses": "external skill" if found else BUNDLED[saver]})
    return out


def _fold_runs(lines):
    """Fold consecutive duplicates and runs of lines that differ only in numbers."""
    out, i = [], 0
    while i < len(lines):
        j = i
        while j + 1 < len(lines) and lines[j + 1] == lines[i]:
            j += 1
        if j > i:
            out.append(f"{lines[i]}  (x{j - i + 1})")
            i = j + 1
            continue
        shape = NUM_RX.sub("#", lines[i])
        j = i
        while j + 1 < len(lines) and NUM_RX.sub("#", lines[j + 1]) == shape and not KEEP_RX.search(lines[j + 1]):
            j += 1
        if j - i >= 3:
            out += [lines[i], f"... {j - i - 1} similar lines ...", lines[j]]
        else:
            out += lines[i:j + 1]
        i = j + 1
    return out


def _fold_traceback(lines):
    """Keep the first frame, the last three frames and the exception line of a Python traceback."""
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith("Traceback (most recent call last)"):
            j = i + 1
            frames = []
            while j < len(lines) and (lines[j].startswith("  ") or not lines[j].strip()):
                frames.append(lines[j]); j += 1
            if len(frames) > 8:
                frames = frames[:2] + [f"  ... {len(frames) - 8} frame lines ..."] + frames[-6:]
            out += [lines[i]] + frames
            i = j
        else:
            out.append(lines[i]); i += 1
    return out


def _trim_json(obj, items, maxstr=300):
    if isinstance(obj, list):
        head = [_trim_json(x, items, maxstr) for x in obj[:items]]
        return head + ([{"_omitted_items": len(obj) - items}] if len(obj) > items else [])
    if isinstance(obj, dict):
        return {k: _trim_json(v, items, maxstr) for k, v in obj.items()}
    if isinstance(obj, str) and len(obj) > maxstr and not KEEP_RX.search(obj):
        return obj[:maxstr] + f"...[+{len(obj) - maxstr} chars]"
    return obj


def squeeze(text, max_lines=200, json_items=3):
    stripped = text.strip()
    if stripped[:1] in "[{":
        try:
            return json.dumps(_trim_json(json.loads(stripped), json_items), indent=1)
        except ValueError:
            pass
    lines = _fold_runs(_fold_traceback(text.splitlines()))
    if len(lines) <= max_lines:
        return "\n".join(lines)
    head_n, tail_n = max_lines * 3 // 10, max_lines * 5 // 10
    middle = lines[head_n:len(lines) - tail_n]
    kept = [l for l in middle if KEEP_RX.search(l)][: max_lines - head_n - tail_n]
    marker = f"... {len(middle) - len(kept)} lines omitted, {len(kept)} error/warning lines kept ..."
    return "\n".join(lines[:head_n] + [marker] + kept + lines[-tail_n:])


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__); return 0 if argv else 2
    cmd, rest = argv[0], argv[1:]
    as_json = "--json" in rest

    def opt(name, default):
        return rest[rest.index(name) + 1] if name in rest and rest.index(name) + 1 < len(rest) else default

    try:
        if cmd == "detect":
            res = detect(opt("--home", os.path.expanduser("~")), opt("--project", os.getcwd()))
            if as_json:
                print(json.dumps(res, indent=2))
            else:
                for r in res:
                    print(f"{r['saver']:<12} {'installed' if r['installed'] else 'missing  '}  uses {r['uses']}")
            return 0
        if cmd == "squeeze":
            src = next((a for a in rest if not a.startswith("--") and a not in
                        (opt("--max-lines", ""), opt("--json-items", ""), opt("--raw-dir", ""))), "-")
            text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8", errors="replace").read()
            out = squeeze(text, int(opt("--max-lines", 200)), int(opt("--json-items", 3)))
            if len(out) >= len(text.rstrip("\n")):
                out = text.rstrip("\n")  # never worse than raw
            elif "--no-raw" not in rest:
                # nothing hidden: the full output stays on disk and the squeezed view says where
                raw_dir = opt("--raw-dir", os.path.join(".ofa", "raw"))
                os.makedirs(raw_dir, exist_ok=True)
                path = os.path.join(raw_dir, hashlib.sha256(text.encode()).hexdigest()[:12] + ".log")
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
                out += f"\n[full output: {path}]"
            print(out)
            if "--stats" in rest:
                print(f"squeeze: {len(text)} -> {len(out)} chars, about {len(text) // 4} -> {len(out) // 4} tokens",
                      file=sys.stderr)
            return 0
        if cmd == "plan":
            if as_json:
                print(json.dumps([{"stage": s, "mode": m, "rule": r} for s, m, r in PLAN], indent=2))
            else:
                for s, m, r in PLAN:
                    print(f"{m:<10} {s:<38} {r}")
            return 0
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr); return 2
    print(f"error: unknown command {cmd}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
