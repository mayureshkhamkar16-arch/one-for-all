#!/usr/bin/env bash
# one-for-all: one-line Mac/Linux installer for Claude Code and every other AI tool found on this machine
# Usage: curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
# Skip the companion skills (ponytail, caveman, i-have-adhd): ... | OFA_NO_COMPANIONS=1 bash
# Install from a local checkout instead of downloading (install.sh and the tests): OFA_SRC=/path/to/one-for-all
# No Python here? A private copy goes to ~/.ofa-python; OFA_NO_PYTHON=1 skips it
# Hook profile: OFA_PROFILE=standard (default), minimal or off

set -euo pipefail

REPO="mayureshkhamkar16-arch/one-for-all"
BRANCH="main"
DEST="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"  # Claude Code reads CLAUDE_CONFIG_DIR when set
TMP="$(mktemp -d)"

echo ""
echo "================================================"
echo "  one-for-all: skill installer (Claude Code + other AI tools)"
echo "================================================"
echo ""

trap 'rm -rf "$TMP"' EXIT

if [ -n "${OFA_SRC:-}" ]; then
  echo "[1/4] Using local copy $OFA_SRC"
  SRC="$OFA_SRC"
else
  echo "[1/4] Downloading from github.com/$REPO..."
  curl -fsSL "https://github.com/$REPO/archive/refs/heads/$BRANCH.tar.gz" -o "$TMP/ofa.tar.gz"
  echo "[2/4] Extracting..."
  tar -xzf "$TMP/ofa.tar.gz" -C "$TMP"
  SRC="$(find "$TMP" -maxdepth 1 -type d -name 'one-for-all-*' | head -1)"
fi
[ -f "$SRC/SKILL.md" ] || { echo "error: download incomplete, SKILL.md missing" >&2; exit 1; }

# Old copies go outside every skills folder; a backup inside one loads as a second skill with the same name.
BACKUP="$HOME/.ofa-backup"
count_files() { find "$1" -type f -not -path '*/.git/*' -not -name .git | wc -l | tr -d ' '; }
WANT="$(count_files "$SRC")"
# Every copy is checked file for file against the source; a short copy stops the install loudly.
check_copy() {
  got="$(count_files "$1")"
  if [ "$got" != "$WANT" ]; then echo "error: $1 has $got of $WANT files; rerun the installer" >&2; exit 1; fi
}
put_skill() {
  # A checkout cloned straight into this skills folder is already installed; never move or strip it.
  if [ -d "$1/one-for-all" ] && [ "$(cd "$1/one-for-all" && pwd -P)" = "$(cd "$SRC" && pwd -P)" ]; then return 0; fi
  if [ -d "$1/one-for-all" ]; then
    mkdir -p "$BACKUP/$2"
    rm -rf "$BACKUP/$2/one-for-all"
    mv "$1/one-for-all" "$BACKUP/$2/one-for-all"
  fi
  mkdir -p "$1"
  cp -R "$SRC" "$1/one-for-all"
  rm -rf "$1/one-for-all/.git"
  check_copy "$1/one-for-all"
  # The Codex plugin's short entry skill; OpenCode would load it instead of the skill. The Claude copy, which the chat
  # zip is built from, loses it at the end.
  [ "$2" = claude ] || rm -rf "$1/one-for-all/.codex-plugin/skills"
}

echo "[3/4] Preparing .claude folders..."
mkdir -p "$DEST/skills" "$DEST/commands" "$DEST/agents"
# Backups made by older installers sit inside the skills folder and load as a duplicate skill.
if [ -d "$DEST/skills/one-for-all.bak" ]; then
  mkdir -p "$BACKUP/claude"
  rm -rf "$BACKUP/claude/one-for-all.bak"
  mv "$DEST/skills/one-for-all.bak" "$BACKUP/claude/one-for-all.bak"
fi

echo "[4/4] Installing skill, commands, agents..."
put_skill "$DEST/skills" claude
cp -R "$DEST/skills/one-for-all/commands/." "$DEST/commands/"
if [ -d "$DEST/skills/one-for-all/dist/claude-agents" ]; then
  cp -R "$DEST/skills/one-for-all/dist/claude-agents/." "$DEST/agents/"
fi

# Other AI tools read the same SKILL.md folder (Agent Skills format). Install only for tools present here.
OTHERS=""
# Kimi Code, OpenClaw, CodeBuddy and Qoder read ~/.agents/skills too (checked in each CLI's source).
SHARED=""
for t in kimi-code:Kimi openclaw:OpenClaw codebuddy:CodeBuddy qoder:Qoder; do
  [ -d "$HOME/.${t%%:*}" ] && SHARED="$SHARED ${t#*:}"
done
if [ -d "$HOME/.codex" ] || [ -d "$HOME/.gemini" ] || [ -d "$HOME/.agents/skills" ]; then
  put_skill "$HOME/.agents/skills" agents   # Codex and Gemini CLI both read ~/.agents/skills
  OTHERS="$OTHERS Codex/Gemini-CLI"
elif [ -n "$SHARED" ]; then
  put_skill "$HOME/.agents/skills" agents
fi
if [ -d "$HOME/.codex" ]; then
  mkdir -p "$HOME/.codex/agents"
  cp "$SRC/dist/codex-agents/"*.toml "$HOME/.codex/agents/"
fi
if [ -d "$HOME/.cursor" ]; then put_skill "$HOME/.cursor/skills" cursor; OTHERS="$OTHERS Cursor"; fi
if [ -d "$HOME/.copilot" ]; then put_skill "$HOME/.copilot/skills" copilot; OTHERS="$OTHERS Copilot"; fi
if [ -d "$HOME/.config/opencode" ]; then put_skill "$HOME/.config/opencode/skills" opencode; OTHERS="$OTHERS OpenCode"; fi
# Qwen Code reads ~/.qwen/skills and Markdown commands in ~/.qwen/commands; Hermes reads ~/.hermes/skills.
if [ -d "$HOME/.qwen" ]; then
  put_skill "$HOME/.qwen/skills" qwen
  mkdir -p "$HOME/.qwen/commands" && cp "$SRC/commands/"ofa-*.md "$HOME/.qwen/commands/"
  OTHERS="$OTHERS Qwen"
fi
if [ -d "$HOME/.hermes" ]; then put_skill "$HOME/.hermes/skills" hermes; OTHERS="$OTHERS Hermes"; fi
OTHERS="$OTHERS$SHARED"

# Hooks switch the output style on at session start and set OFA_SKILL_DIR for the scripts.
PROFILE="${OFA_PROFILE:-standard}"
HOOKS="NOT INSTALLED: no Python 3.8 or newer, and the private copy could not be added (see the [python] line above). Run this installer again, or install Python 3 from python.org first"
[ "$PROFILE" = off ] && HOOKS="off (OFA_PROFILE=off)"
# No Python on this machine: get_python.sh downloads a private one, so nothing in the skill is left out.
PY="$(sh "$DEST/skills/one-for-all/scripts/get_python.sh")" || PY=""
if [ -n "$PY" ]; then
  if [ "$PROFILE" != off ]; then
    "$PY" "$DEST/skills/one-for-all/scripts/install_hooks.py" --profile "$PROFILE" && HOOKS="$PROFILE profile"
  fi
  # ponytail, caveman, i-have-adhd and rtk; a failed download is retried at the next session start.
  if [ "${OFA_NO_COMPANIONS:-0}" != "1" ]; then
    "$PY" "$DEST/skills/one-for-all/scripts/companions.py" install || true
  fi
  # Chat app skills (Claude, ChatGPT, Gemini) can only be added by upload, so leave the ready file where the user looks.
  CHAT_DIR="$HOME/Downloads"; [ -d "$CHAT_DIR" ] || CHAT_DIR="$HOME"
  if "$PY" "$DEST/skills/one-for-all/scripts/build_claude_ai.py" "$CHAT_DIR/one-for-all.zip" >/dev/null; then
    CHAT="upload $CHAT_DIR/one-for-all.zip once in Claude (Settings, Capabilities, Skills), ChatGPT or Gemini (Skills, Create, Upload); covers every chat on that account"
  fi
  # Gemini CLI reads its own command format (TOML), so /ofa-<verb> works there too.
  [ -d "$HOME/.gemini" ] && "$PY" "$DEST/skills/one-for-all/scripts/install_commands.py" --gemini-only >/dev/null
  # OFA_AGENTS=core installs the agents most tasks need; the skill still runs every other agent from its spec.
  [ "${OFA_AGENTS:-full}" = core ] && "$PY" "$DEST/skills/one-for-all/scripts/ofa_manage.py" profile core >/dev/null
  # The record lets list, repair and uninstall find every piece later.
  "$PY" "$DEST/skills/one-for-all/scripts/ofa_manage.py" record >/dev/null && MANAGE="$PY $DEST/skills/one-for-all/scripts/ofa_manage.py list|repair|uninstall"
fi

# Claude Code also loads a skills folder with this manifest as a plugin: every command, agent and hook twice.
# ofa_manage.py record removes it too; this line covers a machine without Python.
rm -f "$DEST/skills/one-for-all/.claude-plugin/plugin.json"
rm -rf "$DEST/skills/one-for-all/.codex-plugin/skills"

echo ""
echo "================================================"
echo "  Install done"
echo "================================================"
echo ""
echo "  Skill:    $DEST/skills/one-for-all ($WANT files, all checked)"
echo "  Commands: $DEST/commands  (/ofa-plan, /ofa-build, ...)"
echo "  Agents:   $DEST/agents"
echo "  Hooks:    $HOOKS"
echo "  Chat apps: ${CHAT:-run python3 $DEST/skills/one-for-all/scripts/build_claude_ai.py, then upload the zip once in Claude (Settings, Capabilities, Skills), ChatGPT or Gemini (Skills, Create, Upload)}"
echo "  Agents profile: ${OFA_AGENTS:-full}"
echo "  Manage:   ${MANAGE:-needs python3}"
echo "  Also in: ${OTHERS:- (no other AI tool found; rerun after installing one)}"
echo ""
echo "  Next: restart your AI tool, then try /ofa-go build me a landing page"
echo "        (tools without slash commands: ask it to use the one-for-all skill)"
echo ""
