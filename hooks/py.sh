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
for p in "$OFA_PYTHON" python3 python py "$HOME/.ofa-python/bin/python3" "$HOME/.ofa-python/python.exe"; do
  [ -n "$p" ] || continue
  found="$(command -v "$p" 2>/dev/null)" || continue
  # A python3 can be there and still not run: the Windows Store stub, the macOS install dialog, a version manager
  # with no version set. Starting one costs time on every hook, so only the usual real places skip the probe.
  if [ "$p" != "$OFA_PYTHON" ]; then
    case "$found" in
      /usr/bin/python3) if [ "$(uname -s)" = Darwin ] && ! xcode-select -p >/dev/null 2>&1; then continue; fi ;;
      /usr/local/bin/python3|/opt/homebrew/bin/python3|*/.ofa-python/*) ;;
      *) "$p" -c 'import sys; sys.exit(sys.version_info < (3, 8))' </dev/null >/dev/null 2>&1 || continue ;;
    esac
  fi
  exec "$p" "$script" "$@"
done
if [ "$name" = style_boot.py ]; then
  if [ "$OFA_NO_PYTHON" = 1 ] || [ "$OFA_OFFLINE" = 1 ]; then
    echo "[OFA] Hooks are idle: no Python 3.8 or newer was found. Tell the user to install Python 3, or to allow the private copy (unset OFA_NO_PYTHON and OFA_OFFLINE)."
  else
    sh "${0%[/\\]*}/../scripts/get_python.sh" </dev/null >/dev/null 2>&1 &
    echo "[OFA] No Python 3.8 or newer was found, so a private copy is being downloaded to ~/.ofa-python. Hooks and scripts work from the next session; until then use this skill's Markdown files directly."
  fi
fi
exit 0
