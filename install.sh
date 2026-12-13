#!/usr/bin/env bash
# One-for-All: one-command installer.
#
# A user-level install runs quick-install.sh on this checkout, so the result is the same as the
# one-line install: the skill in ~/.claude/skills, every /ofa-* command, every agent, the hooks,
# the companion skills, and the skill in every other AI tool found. --project, --dry-run and
# --uninstall work on this checkout in place. Idempotent; settings.json is backed up before a write.
# Works on any POSIX shell with Python 3.8 or newer.
#
# Usage:
#   ./install.sh                           # user-level install, standard hook profile
#   ./install.sh --project                 # install into ./.claude/ instead of ~/.claude/
#   ./install.sh --minimal                 # minimal hook profile (guard + session resume)
#   ./install.sh --no-hooks                # commands only, no hooks
#   ./install.sh --no-companions           # skip ponytail, caveman, i-have-adhd, rtk
#   ./install.sh --dry-run                 # show every planned write, touch nothing
#   ./install.sh --set-author NAME         # set author in plugin.json and marketplace.json
#   ./install.sh --doctor                  # diagnose Python, paths, permissions
#   ./install.sh --uninstall               # remove commands and hooks
#   ./install.sh --help

set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT=""
PROFILE="standard"
NO_HOOKS=0
NO_COMPANIONS=0
UNINSTALL=0
DRY=""
AUTHOR=""
DOCTOR=0

die() { echo "error: $*" >&2; exit 2; }

while [ $# -gt 0 ]; do
  case "$1" in
    --project)   PROJECT="--project" ;;
    --minimal)   PROFILE="minimal" ;;
    --no-hooks)  NO_HOOKS=1 ;;
    --no-companions) NO_COMPANIONS=1 ;;
    --dry-run)   DRY="--dry-run" ;;
    --uninstall) UNINSTALL=1 ;;
    --set-author) shift; AUTHOR="${1:-}"; [ -n "$AUTHOR" ] || die "--set-author requires a name" ;;
    --doctor)    DOCTOR=1 ;;
    -h|--help)
      sed -n '2,17p' "$0"
      exit 0 ;;
    *) die "unknown arg: $1 (try --help)" ;;
  esac
  shift
done

if ! command -v python3 >/dev/null 2>&1; then
  die "python3 is required (3.8+). Use the LITE profile from INSTALL.md section 0 if you cannot install Python."
fi

PY_VER="$(python3 -c 'import sys; print(sys.version_info[0]*100+sys.version_info[1])' 2>/dev/null || echo 0)"
if [ "$PY_VER" -lt 308 ]; then
  die "python3 >= 3.8 required, found $(python3 --version 2>&1)"
fi

if [ "$DOCTOR" -eq 1 ]; then
  echo "one-for-all doctor"
  echo "  skill dir:    $HERE"
  echo "  python:       $(python3 --version 2>&1) at $(command -v python3)"
  echo "  shell:        ${SHELL:-unknown} ($(echo "$BASH_VERSION" 2>/dev/null || true))"
  echo "  user:         $(id -un 2>/dev/null || echo unknown) (uid $(id -u 2>/dev/null || echo ?))"
  CDIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
  echo "  claude dir:   $CDIR $( [ -d "$CDIR" ] && echo exists || echo missing )"
  echo "  settings:     $CDIR/settings.json $( [ -f "$CDIR/settings.json" ] && echo exists || echo missing )"
  echo "  commands:     $(ls "$CDIR/commands" 2>/dev/null | grep -c '^ofa-' || echo 0) ofa-* command(s) present"
  echo "  text linter:  $(python3 -I "$HERE/scripts/lint_text.py" "$HERE" >/dev/null 2>&1 && echo clean || echo dirty)"
  exit 0
fi

if [ -n "$AUTHOR" ]; then
  python3 "$HERE/scripts/set_identity.py" --author "$AUTHOR" $DRY
  if [ $# -eq 0 ] && [ "$UNINSTALL" -eq 0 ]; then
    exit 0
  fi
fi

if [ "$UNINSTALL" -eq 1 ]; then
  python3 "$HERE/scripts/install_hooks.py" --uninstall $PROJECT $DRY
  python3 "$HERE/scripts/install_commands.py" --uninstall $PROJECT $DRY
  [ -z "$DRY" ] && echo "one-for-all: uninstalled" || echo "one-for-all: dry-run complete"
  exit 0
fi

if [ -z "$PROJECT" ] && [ -z "$DRY" ]; then
  [ "$NO_HOOKS" -eq 1 ] && PROFILE=off
  [ "$NO_COMPANIONS" -eq 1 ] && export OFA_NO_COMPANIONS=1
  OFA_SRC="$HERE" OFA_PROFILE="$PROFILE" exec bash "$HERE/quick-install.sh"
fi

python3 "$HERE/scripts/install_commands.py" $PROJECT $DRY
# Agents too, so a project install is as complete as a user install.
if [ -n "$PROJECT" ]; then
  [ -n "$DRY" ] && echo "would copy $(ls "$HERE/dist/claude-agents" | wc -l | tr -d ' ') agents to ./.claude/agents" || { mkdir -p .claude/agents && cp "$HERE/dist/claude-agents/"*.md .claude/agents/; }
fi
if [ "$NO_HOOKS" -eq 0 ]; then
  python3 "$HERE/scripts/install_hooks.py" --profile "$PROFILE" $PROJECT $DRY
fi
if [ "${NO_COMPANIONS:-0}" -eq 0 ] && [ "${OFA_NO_COMPANIONS:-0}" != "1" ]; then
  python3 "$HERE/scripts/companions.py" install $DRY || true
fi

if [ -n "$DRY" ]; then
  echo
  echo "one-for-all: dry-run complete. Re-run without --dry-run to apply."
  exit 0
fi

cat <<EOF

one-for-all installed.

  Skill root:  $HERE
  Commands:    $(ls "$HERE/commands" | grep -c '^ofa-') /ofa-* commands; start with /ofa-go <your idea>
  Hooks:       $([ "$NO_HOOKS" -eq 1 ] && echo 'skipped' || echo "profile=$PROFILE (output style on at session start)")
  Companions:  $([ "${NO_COMPANIONS:-0}" -eq 1 ] || [ "${OFA_NO_COMPANIONS:-0}" = "1" ] && echo 'skipped' || echo 'ponytail, caveman, i-have-adhd (see lines above)')

Controls:
  OFA_GUARD_ALLOW=1              disable the destructive-command guard for a session
  OFA_GUARD_SKIP='pat1,pat2'     allow specific commands (substring match)
  OFA_HOOK_PROFILE=off|minimal   override at runtime
  OFA_WORK_DIR=.ofa              override the working folder

Start a new Claude Code session so the commands and hooks load.
EOF
