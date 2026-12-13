#!/usr/bin/env python3
"""Destructive-command guard (PreToolUse hook for Bash and PowerShell).

Reads the pending tool call from argv or stdin JSON and exits:
  0 → allow
  2 → block with a message on stderr (Claude Code reads exit 2 as block)

Blocked by default (configurable via env var OFA_GUARD_ALLOW):
  - rm -rf of absolute paths outside the project, in any flag order
  - recursive deletes of the home folder or a drive root (rm, Remove-Item -Recurse, rd /s)
  - git push --force / --force-with-lease to main or master
  - git reset --hard
  - git clean -fd
  - DROP TABLE, TRUNCATE TABLE (SQL in shell quotes)
  - curl ... | sh / bash
  - sudo rm -rf
  - :(){:|:&};:

This is a blocker, not a nag: the user approves by typing the command again in
the chat after confirming, or disables by setting OFA_GUARD_ALLOW=1.

Usage: python3 scripts/guard_destructive.py "<command>"   (or the hook JSON on stdin)
"""
from __future__ import annotations

import json
import os
import re
import sys

ALLOW = os.environ.get("OFA_GUARD_ALLOW") == "1"
SKIP = [s.strip() for s in os.environ.get("OFA_GUARD_SKIP", "").split(",") if s.strip()]

# A recursive delete: rm -rf, rm -fr, rm -r -f, rm --recursive, Remove-Item -Recurse, rd /s.
RECURSIVE = r"\b(?:rm|rmdir|rd|ri|del|erase|Remove-Item)\b(?=[^;&|\n]*\s(?:-[rfvid]*r[rfvid]*|-rec?u?r?s?e?|--recursive|/s)(?![\w-]))[^;&|\n]*?\s[\"']?"
END = r"[\\/]?\*?[\"']?(?=\s|$|[;&|)])"
# The home folder itself or a folder directly inside it; deeper paths such as ~/app/node_modules stay allowed.
HOME_DIR = r"(?:~|\$HOME\b|\$\{HOME\}|\$env:(?:USERPROFILE|HOME)\b|%USERPROFILE%)[\"']?(?:[\\/][^\\/\s;&|\"']+)?"
DRIVE = r"[a-z]:(?:[\\/]+(?:Windows|Program Files[^\\/\"']*|Users(?:[\\/]+[^\\/\"';&|]+)?))?"

PATTERNS = [
    (r"\brm(?=[^;&|\n]*\s(?:-[rfvid]*r|--recursive))\s+(?:-\S+\s+)+[\"']?/(?!tmp|var/tmp)", "rm -rf on an absolute non-tmp path"),
    (RECURSIVE + HOME_DIR + END, "recursive delete of the home folder or a folder directly in it"),
    (RECURSIVE + DRIVE + END, "recursive delete of a drive, Windows or user folder"),
    (r"\bsudo\s+rm\s+-rf?\b", "sudo rm -rf"),
    (r"\bgit\s+push\s+.*--force(?!-with-lease)", "git push --force (not --force-with-lease)"),
    (r"\bgit\s+push\s+.*--force-with-lease.*\b(main|master|prod|production)\b", "force-push to protected branch"),
    (r"\bgit\s+reset\s+--hard\b", "git reset --hard"),
    (r"\bgit\s+clean\s+-[fd]+\b", "git clean -fd"),
    (r"\bDROP\s+TABLE\b", "DROP TABLE"),
    (r"\bTRUNCATE\s+TABLE\b", "TRUNCATE TABLE"),
    (r"\|\s*(sh|bash)\s*$", "pipe to shell"),
    (r"curl\s+[^|]+\|\s*(sh|bash)", "curl | sh"),
    (r":\(\)\s*{\s*:\|\s*:&\s*}\s*;:", "fork bomb"),
    (r"\bdd\s+if=.*\bof=/dev/(sd|nvme|xvd)", "dd to a raw block device"),
    (r"\bmkfs\.", "mkfs on a filesystem"),
    (r"\bchmod\s+-R\s+0?777\s+/", "chmod 777 on root path"),
]


def main() -> int:
    if ALLOW:
        return 0
    cmd = " ".join(sys.argv[1:]).strip()
    if not cmd and not sys.stdin.isatty():
        # Claude Code sends the pending tool call as JSON on stdin (there is no CLAUDE_TOOL_INPUT_* variable).
        try:
            cmd = str((json.loads(sys.stdin.read() or "{}").get("tool_input") or {}).get("command") or "")
        except ValueError:
            return 0
    if not cmd:
        return 0
    for skip in SKIP:
        if skip and skip in cmd:
            return 0
    for pat, name in PATTERNS:
        if re.search(pat, cmd, flags=re.IGNORECASE):
            print(
                f"[OFA guard] blocked: {name}\n"
                f"  command: {cmd}\n"
                f"  to proceed: confirm in chat and re-run, or set OFA_GUARD_ALLOW=1 for this session.",
                file=sys.stderr,
            )
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
