#!/usr/bin/env bash
# one-for-all: one-line installer for macOS, Linux, WSL and other POSIX shells (bash 3.2+).
#   curl -fsSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/v3.8.0/quick-install.sh | bash
#   ... | bash -s -- --dry-run          print every file, hook and setting it would touch, change nothing
#   ... | bash -s -- --uninstall        remove everything OFA put here (settings keep every non-OFA entry)
#   ... | bash -s -- --list             AI tools this installer knows, tier, found here or not
#   ... | bash -s -- --tool gemini      only these tools (repeat --tool); Claude Code is the default target
#   ... | bash -s -- --rtk-hook         also let rtk patch Claude Code (consent; backed up; undo: companions.py rtk-hook off)
# The download is the pinned release tarball, checked against the release SHA256SUMS before anything is unpacked.
# Env: OFA_SRC=/path (use a local checkout, no download), OFA_VERSION=vX.Y.Z, OFA_NO_COMPANIONS=1,
#      OFA_PROFILE=standard|minimal|off (hooks), OFA_AGENTS=core|full, CLAUDE_CONFIG_DIR (Claude Code's own).
# No Python 3.8+ here? A private copy (pinned, SHA-256 checked) goes to ~/.ofa-python; OFA_NO_PYTHON=1 skips it.

set -euo pipefail
umask 022

REPO="mayureshkhamkar16-arch/one-for-all"
VERSION="${OFA_VERSION:-v3.8.0}"
DEST="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
MODE=install DRY=0 TOOLS="" RTK_HOOK=0
while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) DRY=1 ;;
    --uninstall) MODE=uninstall ;;
    --list) MODE=list ;;
    --rtk-hook) RTK_HOOK=1 ;;
    --tool) [ $# -ge 2 ] || { echo "error: --tool needs a name (see --list)" >&2; exit 2; }; TOOLS="$TOOLS --tool $2"; shift ;;
    -h|--help) sed -n '2,12p' "$0" 2>/dev/null || true; exit 0 ;;
    *) echo "error: unknown option $1 (try --help)" >&2; exit 2 ;;
  esac
  shift
done
# Claude Code's folder always holds the master copy the manager and hooks run from.
[ -n "$TOOLS" ] && TOOLS="--tool claude-code$TOOLS"
# Exact shape only: anything else could steer the download URL.
printf '%s' "$VERSION" | grep -Eq '^v[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4}$' || { echo "error: OFA_VERSION must look like v1.2.3" >&2; exit 2; }

if [ "$MODE" = uninstall ]; then
  MANAGE="$DEST/skills/one-for-all/scripts/ofa_manage.py"
  PY="$(sh "$DEST/skills/one-for-all/scripts/get_python.sh" --find 2>/dev/null)" || PY=""
  [ -n "$PY" ] || { echo "error: uninstall needs Python 3.8+" >&2; exit 1; }
  [ -f "$MANAGE" ] || { echo "one-for-all is not installed at $DEST/skills/one-for-all; nothing to remove"; exit 0; }
  if [ "$DRY" = 1 ]; then exec "$PY" -I "$MANAGE" uninstall --purge --dry-run; fi
  # Run from a copy: the purge deletes the folder this script lives in.
  RUN="$(mktemp -d)"; trap 'rm -rf "$RUN"' EXIT
  cp -R "$DEST/skills/one-for-all/scripts" "$DEST/skills/one-for-all/commands" "$DEST/skills/one-for-all/dist" \
        "$DEST/skills/one-for-all/hooks" "$DEST/skills/one-for-all/.claude-plugin" "$RUN/" 2>/dev/null || true
  cp "$DEST/skills/one-for-all/SKILL.md" "$RUN/" 2>/dev/null || true
  "$PY" -I "$RUN/scripts/ofa_manage.py" uninstall --purge
  echo "one-for-all removed. Restart your AI tool."
  exit 0
fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
sha256() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1"; else shasum -a 256 "$1"; fi | awk '{print $1}'; }

if [ -n "${OFA_SRC:-}" ]; then
  SRC="$OFA_SRC"
  echo "[OFA] source: local copy $SRC"
else
  BASE="https://github.com/$REPO/releases/download/$VERSION"
  ASSET="one-for-all-$VERSION.tar.gz"
  echo "[OFA] downloading $ASSET ($VERSION, pinned)"
  curl -fsSL --proto '=https' --tlsv1.2 --retry 3 "$BASE/$ASSET" -o "$TMP/$ASSET" \
    || { echo "error: download failed: $BASE/$ASSET (offline, proxy or version not released?)" >&2; exit 1; }
  curl -fsSL --proto '=https' --tlsv1.2 --retry 3 "$BASE/SHA256SUMS" -o "$TMP/SHA256SUMS" \
    || { echo "error: could not fetch SHA256SUMS; refusing to install an unchecked download" >&2; exit 1; }
  WANT="$(awk -v f="$ASSET" '$2==f || $2=="*"f {print $1}' "$TMP/SHA256SUMS" | head -1)"
  GOT="$(sha256 "$TMP/$ASSET")"
  if [ -z "$WANT" ] || [ "$WANT" != "$GOT" ]; then
    echo "error: checksum mismatch for $ASSET (want ${WANT:-none}, got $GOT); nothing installed" >&2; exit 1
  fi
  echo "[OFA] checksum ok: $GOT"
  # The archive is ours and checked; still refuse absolute or parent paths before unpacking.
  if tar -tzf "$TMP/$ASSET" | grep -Eq '(^/|(^|/)\.\.(/|$))'; then echo "error: unsafe path in archive" >&2; exit 1; fi
  mkdir "$TMP/x" && tar -xzf "$TMP/$ASSET" -C "$TMP/x"
  SRC="$(find "$TMP/x" -mindepth 1 -maxdepth 1 -type d | head -1)"
fi
[ -f "$SRC/SKILL.md" ] || { echo "error: download incomplete, SKILL.md missing" >&2; exit 1; }

# No Python 3.8+ on this machine: get_python.sh fetches a private one, so nothing in the skill is left out.
# --list and --dry-run only look; neither downloads anything.
PY_NEW=0; [ -e "$HOME/.ofa-python" ] || PY_NEW=1
if [ "$MODE" = list ] || [ "$DRY" = 1 ]; then PY="$(sh "$SRC/scripts/get_python.sh" --find)" || PY=""
else PY="$(sh "$SRC/scripts/get_python.sh")" || PY=""; fi

if [ "$MODE" = list ]; then
  [ -n "$PY" ] || { echo "error: --list needs Python 3.8+" >&2; exit 1; }
  exec "$PY" -I "$SRC/scripts/adapters.py" list
fi

if [ "$DRY" = 1 ]; then
  echo "[OFA] dry run: nothing below is written"
  if [ -z "$PY" ]; then echo "[claude-code] skill   would copy: $DEST/skills/one-for-all (Python 3.8+ missing: Claude Code only)"; exit 0; fi
  # shellcheck disable=SC2086
  "$PY" -I "$SRC/scripts/adapters.py" plan --src "$SRC" $TOOLS
  if [ "${OFA_PROFILE:-standard}" != off ]; then
    OFA_SKILL_DIR="$DEST/skills/one-for-all" "$PY" -I "$SRC/scripts/install_hooks.py" --profile "${OFA_PROFILE:-standard}" --dry-run
  fi
  [ "${OFA_NO_COMPANIONS:-0}" = 1 ] || "$PY" -I "$SRC/scripts/companions.py" install --dry-run $([ "$RTK_HOOK" = 1 ] && echo --rtk-hook) || true
  echo "[OFA] would write: $HOME/.one-for-all/ (install state), ${HOME}/Downloads/one-for-all.zip or $HOME/one-for-all.zip (chat app upload)"
  exit 0
fi

# Folders this install creates are recorded so a purge can remove them again when empty.
REL_DEST="${DEST#"$HOME"/}"
CANDIDATES="$REL_DEST $REL_DEST/skills $REL_DEST/commands $REL_DEST/agents .agents .agents/skills .codex/agents .gemini/commands .qwen/skills .qwen/commands .copilot/skills .cline/skills .cursor/skills .config/opencode/skills .hermes/skills .local .local/bin .local/share"
NEW_DIRS=""
for d in $CANDIDATES; do [ -e "$HOME/$d" ] || NEW_DIRS="$NEW_DIRS $d"; done

# Backups made by older installers sit inside the skills folder and load as a duplicate skill.
if [ -d "$DEST/skills/one-for-all.bak" ]; then
  mkdir -p "$HOME/.ofa-backup/claude"
  rm -rf "$HOME/.ofa-backup/claude/one-for-all.bak"
  mv "$DEST/skills/one-for-all.bak" "$HOME/.ofa-backup/claude/one-for-all.bak"
fi

if [ -z "$PY" ]; then
  # Without Python only Claude Code gets the skill; hooks, other tools and the manager need Python 3.8+.
  echo "[OFA] Python 3.8+ not found: installing for Claude Code only"
  if [ -d "$DEST/skills/one-for-all" ]; then mkdir -p "$HOME/.ofa-backup/claude"; rm -rf "$HOME/.ofa-backup/claude/one-for-all"; mv "$DEST/skills/one-for-all" "$HOME/.ofa-backup/claude/"; fi
  mkdir -p "$DEST/skills" "$DEST/commands" "$DEST/agents"
  cp -R "$SRC" "$DEST/skills/one-for-all" && rm -rf "$DEST/skills/one-for-all/.git"
  cp "$SRC/commands/"ofa-*.md "$DEST/commands/"
  cp "$SRC/dist/claude-agents/"*.md "$DEST/agents/"
  rm -rf "$DEST/skills/one-for-all/.claude-plugin/plugin.json" "$DEST/skills/one-for-all/.codex-plugin/skills"
  echo "  Hooks, other AI tools, companions: NOT INSTALLED: no Python 3.8 or newer, and the private copy could not be added (see the [python] line above). Run this installer again, or install Python 3 from python.org first"
  echo "[OFA] done. Restart Claude Code, then try /ofa-go build me a landing page"
  exit 0
fi

# shellcheck disable=SC2086
"$PY" -I "$SRC/scripts/adapters.py" install --src "$SRC" $TOOLS
SKILL="$DEST/skills/one-for-all"
[ -f "$SKILL/SKILL.md" ] || { echo "error: $SKILL/SKILL.md missing after copy" >&2; exit 1; }

PROFILE="${OFA_PROFILE:-standard}"
HOOKS="off (OFA_PROFILE=off)"
[ "$PROFILE" = off ] || HOOKS="NOT INSTALLED (see the error above); retry: $PY $SKILL/scripts/install_hooks.py"
if [ "$PROFILE" != off ]; then "$PY" -I "$SKILL/scripts/install_hooks.py" --profile "$PROFILE" >/dev/null && HOOKS="$PROFILE profile"; fi
if [ "${OFA_NO_COMPANIONS:-0}" != 1 ]; then
  # Optional: a failed download is reported, never fatal; rtk falls back to token_saver.
  "$PY" -I "$SKILL/scripts/companions.py" install $([ "$RTK_HOOK" = 1 ] && echo --rtk-hook) || true
fi
CHAT_DIR="$HOME/Downloads"; [ -d "$CHAT_DIR" ] || CHAT_DIR="$HOME"
CHAT="run $PY $SKILL/scripts/build_claude_ai.py, then upload the zip in your chat app's Skills settings"
# From the checked source, not the installed copy: the chat app needs the plugin manifest a skills folder must not hold.
if "$PY" -I "$SRC/scripts/build_claude_ai.py" "$CHAT_DIR/one-for-all.zip" >/dev/null; then
  CHAT="upload $CHAT_DIR/one-for-all.zip once in Claude (Settings, Capabilities, Skills), ChatGPT or Gemini (Skills, Create, Upload); covers every chat on that account"
fi
[ "${OFA_AGENTS:-full}" = core ] && "$PY" -I "$SKILL/scripts/ofa_manage.py" profile core >/dev/null
CREATED=""
for d in $NEW_DIRS; do [ -e "$HOME/$d" ] && CREATED="$CREATED $d"; done
[ "$PY_NEW" = 1 ] && [ -d "$HOME/.ofa-python" ] && CREATED="$CREATED .ofa-python"
"$PY" -I "$SKILL/scripts/ofa_manage.py" record --created "$CREATED .one-for-all .ofa-backup" >/dev/null

# Claude Code also loads a skills folder with this manifest as a plugin: every command, agent and hook twice.
# ofa_manage.py record removes it too; this line covers a machine without Python.
rm -f "$DEST/skills/one-for-all/.claude-plugin/plugin.json"
rm -rf "$DEST/skills/one-for-all/.codex-plugin/skills"

echo ""
echo "  Installed one-for-all ${VERSION} ($(find "$SKILL" -type f | wc -l | tr -d ' ') files, checked)"
echo "  Hooks:     $HOOKS"
echo "  Agents profile: ${OFA_AGENTS:-full}"
echo "  Chat apps: $CHAT"
echo "  Check:     $PY $SKILL/scripts/doctor.py --install"
echo "  Remove:    curl -fsSL https://raw.githubusercontent.com/$REPO/$VERSION/quick-install.sh | bash -s -- --uninstall"
echo "  Next: restart your AI tool, then try /ofa-go build me a landing page"
echo ""
