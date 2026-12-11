#!/usr/bin/env python3
"""Rebuild the one-for-all skill folder from the text packs of the claude.ai build.

  python3 unpack.py [DEST]   default DEST: /tmp/one-for-all

claude.ai keeps at most 200 files per skill and drops archives inside the upload, so the build ships the
skill as real files plus plain-text packs (packs/*.txt). This writes every file back, byte for byte, then checks each one
against MANIFEST.txt (SHA-256) and exits 1 if any file is missing or different. Stdlib only.
"""
import base64
import hashlib
import sys
from pathlib import Path

sys.dont_write_bytecode = True
# Split so this source never contains a full marker and can pack itself.
HEAD, END = "@@@OFA-" + "FILE ", "@@@OFA-" + "END@@@"


def unpack(packs, dest):
    count = 0
    for pack in sorted(packs):
        text = pack.read_bytes().decode("utf-8")  # read_text would turn CRLF into LF
        pos = 0
        while True:
            start = text.find(HEAD, pos)
            if start < 0:
                break
            eol = text.index("\n", start)
            path, enc = text[start + len(HEAD):eol].rstrip("@").split(" ")
            stop = text.index("\n" + END, eol)
            body = text[eol + 1:stop]
            target = (dest / path).resolve()
            if dest.resolve() not in target.parents:
                raise SystemExit(f"refusing path outside {dest}: {path}")
            target.parent.mkdir(parents=True, exist_ok=True)
            if enc == "base64":
                target.write_bytes(base64.b64decode(body))
            else:
                target.write_bytes(body.encode("utf-8"))
            count += 1
            pos = stop + len(END) + 1
    return count


def verify(manifest, dest):
    """Return the paths in the manifest that are missing or differ in dest."""
    bad = []
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, path = line.split("  ", 1)
        f = dest / path
        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != digest:
            bad.append(path)
    return bad


def copy_real(manifest, here, dest):
    """Copy the files shipped as real files next to this script; skip any that differ (SKILL.md carries a note)."""
    count = 0
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, path = line.split("  ", 1)
        src = here / path
        if src.is_file() and hashlib.sha256(src.read_bytes()).hexdigest() == digest:
            target = dest / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(src.read_bytes())
            count += 1
    return count


def main(argv):
    dest = Path(argv[0] if argv else "/tmp/one-for-all")
    here = Path(__file__).resolve().parent
    manifest = here / "MANIFEST.txt"
    n = copy_real(manifest, here, dest) if manifest.is_file() else 0
    n += unpack(list((here / "packs").glob("*.txt")), dest)
    print(f"unpacked {n} files to {dest}")
    if not manifest.is_file():
        return 0 if n else 1
    total = len(manifest.read_text(encoding="utf-8").splitlines())
    bad = verify(manifest, dest)
    if bad:
        print(f"error: {len(bad)} of {total} files missing or different: " + ", ".join(bad[:20]), file=sys.stderr)
        return 1
    print(f"{total}/{total} files verified")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
