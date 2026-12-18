#!/usr/bin/env bash
# Install lifecycle check in a throwaway HOME: install, doctor, smoke, uninstall, assert zero leftovers,
# reinstall, assert identical state; ROUNDS times (default 3). Never touches the real home folder.
#   bash gold/lifecycle.sh [SRC] [ROUNDS]      OFA_NO_COMPANIONS=0 also exercises companions and rtk (network)
set -euo pipefail
SRC="$(cd "${1:-$(dirname "$0")/..}" && pwd)"; ROUNDS="${2:-3}"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
export HOME="$T" USERPROFILE="$T" OFA_SRC="$SRC" OFA_NO_COMPANIONS="${OFA_NO_COMPANIONS:-1}" PYTHONDONTWRITEBYTECODE=1
unset CLAUDE_CONFIG_DIR XDG_DATA_HOME XDG_CONFIG_HOME
PY="$(command -v python3 || command -v python)"
mkdir -p "$T/.gemini" "$T/.qwen" "$T/.codex" "$T/Downloads" "$T/.claude"
# A user's own settings must come back byte for byte.
printf '%s\n' '{"theme":"mine","hooks":{"Stop":[{"matcher":"x","hooks":[{"type":"command","command":"echo me"}]}]}}' > "$T/.claude/settings.json"
sum() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$@"; else shasum -a 256 "$@"; fi; }
snap() { (cd "$T" && find . -mindepth 1 | LC_ALL=C sort && cat .claude/settings.json); }
state() { (cd "$T" && find . -type f ! -path './.one-for-all/*' ! -name one-for-all.zip | LC_ALL=C sort | while read -r f; do sum "$f"; done); }
BEFORE="$(snap)"
t0=$(date +%s)
for i in $(seq 1 "$ROUNDS"); do
  bash "$SRC/quick-install.sh" >/dev/null
  S1="$(state)"
  "$PY" -I "$T/.claude/skills/one-for-all/scripts/doctor.py" --install >/dev/null \
    || { "$PY" -I "$T/.claude/skills/one-for-all/scripts/doctor.py" --install; echo "FAIL doctor, round $i"; exit 1; }
  "$PY" -I "$T/.claude/skills/one-for-all/scripts/route.py" "build a landing page" | grep -q "MODE:" || { echo "FAIL smoke"; exit 1; }
  bash "$SRC/quick-install.sh" --uninstall >/dev/null
  AFTER="$(snap)"
  if [ "$BEFORE" != "$AFTER" ]; then echo "FAIL leftovers, round $i:"; diff <(echo "$BEFORE") <(echo "$AFTER") | head -40; exit 1; fi
  bash "$SRC/quick-install.sh" >/dev/null
  S2="$(state)"
  if [ "$S1" != "$S2" ]; then echo "FAIL reinstall differs, round $i:"; diff <(echo "$S1") <(echo "$S2") | head; exit 1; fi
  bash "$SRC/quick-install.sh" --uninstall >/dev/null
  echo "lifecycle round $i: ok"
done
echo "lifecycle: $ROUNDS rounds ok in $(( $(date +%s) - t0 ))s"
