#!/usr/bin/env python3
"""Print the active OFA output style at session start, so it is on before the skill itself loads.

Wired as a SessionStart hook: Claude Code adds this stdout to the session context.
Style: .ofa/style (written by /ofa-caveman, /ofa-ponytail, ...), else $OFA_STYLE, else combo. "off" prints nothing.
The rules come from references/24-output-styles.md, the single source of truth. Stdlib only.

Usage: python3 scripts/style_boot.py [--style NAME]
OFA_SESSION_CONTEXT_MAX caps the characters this hook adds to the session (default 4000).
"""
import contextlib
import io
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
REF = Path(__file__).resolve().parent.parent / "references" / "24-output-styles.md"
STYLES = {"adhd": "## Default: ADHD", "caveman": "## Mode: caveman", "ponytail": "## Mode: ponytail",
          "impeccable": "## Mode: impeccable", "combo": "## Mode: combo"}


def section(text, heading):
    m = re.search(rf"^{re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""


def pick(argv):
    if "--style" in argv and argv.index("--style") + 1 < len(argv):
        return argv[argv.index("--style") + 1]
    f = Path(".ofa/style")
    if f.is_file() and f.read_text(encoding="utf-8").strip():
        return f.read_text(encoding="utf-8").split()[0]
    return os.environ.get("OFA_STYLE", "").strip() or "combo"


def python3_runs():
    """False when `python3` is missing, or is the Windows Store or macOS stub that only opens an installer."""
    exe = shutil.which("python3")
    if not exe or sys.platform == "darwin" and exe == "/usr/bin/python3" and subprocess.run(
            ["xcode-select", "-p"], capture_output=True, check=False).returncode:
        return False
    try:
        return subprocess.run([exe, "-c", ""], stdin=subprocess.DEVNULL, capture_output=True, timeout=10, check=False).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def python3_note():
    """"" when `python3` runs; else what to run instead. The main session and every subagent need it, for their specs all say `python3`."""
    if python3_runs():
        return ""
    return (f'`python3` may not run on this machine. Wherever one-for-all says `python3` and it fails, run "{Path(sys.executable).as_posix()}" instead.')


def add_python3():
    """Give this session's Bash commands, subagents' too, a `python3` that starts the Python this hook runs with."""
    env_file = os.environ.get("CLAUDE_ENV_FILE")
    if not env_file:
        return
    shim = Path.home() / ".ofa-python" / "shim"
    try:
        shim.mkdir(parents=True, exist_ok=True)
        (shim / "python3").write_bytes(f'#!/bin/sh\nexec {shlex.quote(Path(sys.executable).as_posix())} "$@"\n'.encode())
        (shim / "python3").chmod(0o755)
        folder = re.sub(r"^([A-Za-z]):", lambda m: "/" + m[1].lower(), shim.as_posix())  # Git Bash splits PATH at every colon
        with open(env_file, "a", encoding="utf-8", newline="\n") as f:
            f.write(f'export PATH={shlex.quote(folder)}:"$PATH"\n')
    except OSError:
        pass  # the printed note still names the Python to use


def main(argv):
    style = pick(argv).lower()
    if style == "off":
        return 0
    if style not in STYLES or not REF.is_file():
        style = "combo" if REF.is_file() else ""
    if not style:
        return 0
    text = REF.read_text(encoding="utf-8")
    print(f"[OFA] Output style: {style}. Follow it in every reply this session. "
          "Switch: /ofa-adhd, /ofa-caveman, /ofa-ponytail, /ofa-combo, /ofa-impeccable; OFA_STYLE=off disables.")
    note = python3_note()
    if note:
        add_python3()
        print("[OFA] " + note)
    print(section(text, STYLES[style]))
    print("\nAlways on:\n" + section(text, "## Anti-yap rule (always on, every style)"))
    print("\nToken saving: load only the files `scripts/route.py` lists under LOAD; squeeze big logs, JSON and traces "
          "with `scripts/token_saver.py squeeze` before reading them; never compress deliverables (code, docs, legal text).")
    # Plugin installs run no install script, so companion skills are fetched from here, detached.
    try:
        for sub in ("auto", "rtk-line"):  # rtk-line prints exactly one line: rtk active, or the token_saver fallback
            r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "companions.py"), sub],
                               capture_output=True, text=True, timeout=15)
            print(r.stdout.strip()) if r.stdout.strip() else None
    except (OSError, subprocess.SubprocessError):
        pass
    return 0


def capped(argv):
    # Session-start text is paid for on every turn, so a hard cap keeps one hook from eating the context.
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = main(argv)
    try:
        cap = int(os.environ.get("OFA_SESSION_CONTEXT_MAX", "4000"))
    except ValueError:
        cap = 4000
    out = buf.getvalue()
    if cap > 0 and len(out) > cap:
        out = out[:cap].rstrip() + "\n[OFA] style text cut at OFA_SESSION_CONTEXT_MAX\n"
    sys.stdout.write(out)
    return code


if __name__ == "__main__":
    sys.exit(capped(sys.argv[1:]))
