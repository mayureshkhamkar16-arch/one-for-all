#!/bin/sh
# Runs one OFA hook script with a Python that works. A missing script or a missing Python exits 0, because
# Claude Code reads exit 2 as "block" and one broken path would stop every tool call.
# Usage: sh hooks/py.sh <script.py> [args...]
script="${0%[/\\]*}/../scripts/$1"
name="$1"
[ -f "$script" ] || exit 0
shift
export PYTHONUTF8=1
# OFA_PYTHON is the interpreter the installer ran with.
for p in "$OFA_PYTHON" python3 python py; do
  [ -n "$p" ] || continue
  found="$(command -v "$p" 2>/dev/null)" || continue
  # Windows ships a fake python3 that only opens the Store, and plain python can be Python 2: probe those.
  case "$p $found" in
    *WindowsApps*|python\ *|py\ *) "$p" -c 'import sys; sys.exit(sys.version_info < (3, 8))' </dev/null >/dev/null 2>&1 || continue ;;
  esac
  exec "$p" "$script" "$@"
done
[ "$name" = style_boot.py ] && echo "[OFA] Hooks are idle: no Python 3.8 or newer was found. Tell the user to install Python 3 and rerun the one-for-all installer."
exit 0
