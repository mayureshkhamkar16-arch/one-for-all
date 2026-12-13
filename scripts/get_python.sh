#!/bin/sh
# Prints a Python 3.8+ that runs. When the machine has none, first downloads a private copy to ~/.ofa-python:
# pinned in python_pins.txt, checked by SHA-256, no admin rights, PATH and system Python untouched.
# Usage: sh scripts/get_python.sh [--find]     --find never downloads; neither do OFA_NO_PYTHON=1 and OFA_OFFLINE=1
dir="$HOME/.ofa-python"
pins="$(dirname "$0")/python_pins.txt"

runs() {
  found="$(command -v "$1" 2>/dev/null)" || return 1
  # On a Mac without developer tools this one only opens an install dialog.
  if [ "$found" = /usr/bin/python3 ] && [ "$(uname -s)" = Darwin ] && ! xcode-select -p >/dev/null 2>&1; then return 1; fi
  "$1" -c 'import sys; sys.exit(sys.version_info < (3, 8))' </dev/null >/dev/null 2>&1
}
find_python() {
  for p in python3 python py "$dir/bin/python3" "$dir/python.exe"; do
    if runs "$p"; then echo "$p"; return 0; fi
  done
  return 1
}
fail() { echo "[python] $1" >&2; exit 1; }

find_python && exit 0
if [ "${1:-}" = --find ] || [ "${OFA_NO_PYTHON:-}" = 1 ] || [ "${OFA_OFFLINE:-}" = 1 ]; then exit 1; fi

case "$(uname -m)" in
  x86_64|amd64) arch=x86_64 ;;
  arm64|aarch64) arch=aarch64 ;;
  *) fail "no private Python for this processor: $(uname -m)" ;;
esac
exe=bin/python3
case "$(uname -s)" in
  Darwin) os=apple-darwin ;;
  Linux) os=unknown-linux-gnu; if ls /lib/ld-musl-* >/dev/null 2>&1; then os=unknown-linux-musl; fi ;;
  MINGW*|MSYS*|CYGWIN*) os=pc-windows-msvc; exe=python.exe ;;
  *) fail "no private Python for this system: $(uname -s)" ;;
esac
# shellcheck disable=SC2046
set -- $(grep "^$arch-$os " "$pins" | tr -d '\r')
[ $# -eq 3 ] || fail "no pin for $arch-$os"

echo "[python] none found; downloading a private copy to $dir (about 25 MB)..." >&2
new="$dir.new.$$"
trap 'cd /; rm -rf "$new"' EXIT
mkdir -p "$new" && cd "$new" || fail "cannot write to $new"
curl -fsSL --retry 3 --connect-timeout 20 "$3" -o python.tar.gz || fail "download failed: $3"
if command -v sha256sum >/dev/null 2>&1; then got="$(sha256sum < python.tar.gz)"; else got="$(shasum -a 256 < python.tar.gz)"; fi
[ "${got%% *}" = "$2" ] || fail "checksum mismatch, nothing installed"
tar -xzf python.tar.gz || fail "cannot unpack the download"
runs "$new/python/$exe" || fail "the downloaded Python does not run on this system"
rm -rf "$dir"
mv "$new/python" "$dir" || fail "cannot write to $dir"
find_python
