#!/usr/bin/env bash
# one-for-all: one-line Mac/Linux installer for Claude Code
# Usage: curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash

set -euo pipefail

REPO="mayureshkhamkar16-arch/one-for-all"
BRANCH="main"
DEST="$HOME/.claude"
TMP="$(mktemp -d)"

echo ""
echo "================================================"
echo "  one-for-all: Claude Code skill installer"
echo "================================================"
echo ""

trap 'rm -rf "$TMP"' EXIT

echo "[1/4] Downloading from github.com/$REPO..."
curl -sSL "https://github.com/$REPO/archive/refs/heads/$BRANCH.tar.gz" -o "$TMP/ofa.tar.gz"

echo "[2/4] Extracting..."
tar -xzf "$TMP/ofa.tar.gz" -C "$TMP"
SRC="$(find "$TMP" -maxdepth 1 -type d -name 'one-for-all-*' | head -1)"

echo "[3/4] Preparing .claude folders..."
mkdir -p "$DEST/skills" "$DEST/commands" "$DEST/agents"

if [ -d "$DEST/skills/one-for-all" ]; then
  rm -rf "$DEST/skills/one-for-all.bak" 2>/dev/null || true
  mv "$DEST/skills/one-for-all" "$DEST/skills/one-for-all.bak"
fi

echo "[4/4] Installing skill, commands, agents..."
cp -R "$SRC" "$DEST/skills/one-for-all"
cp -R "$DEST/skills/one-for-all/commands/." "$DEST/commands/"
if [ -d "$DEST/skills/one-for-all/dist/claude-agents" ]; then
  cp -R "$DEST/skills/one-for-all/dist/claude-agents/." "$DEST/agents/"
fi

echo ""
echo "================================================"
echo "  Install done"
echo "================================================"
echo ""
echo "  Skill:    $DEST/skills/one-for-all"
echo "  Commands: $DEST/commands  (/ofa-plan, /ofa-build, ...)"
echo "  Agents:   $DEST/agents"
echo ""
echo "  Next: restart Claude Code, then try /ofa-go build me a landing page"
echo ""
