#!/usr/bin/env python3
"""Build the claude.ai upload zip for one-for-all.

claude.ai refuses a skill zip with more than 200 files and drops archives inside it, and OFA has about 600
files. The upload therefore holds SKILL.md (with a short note on top), LICENSE.txt, unpack.py and a few
plain-text packs (packs/*.txt) that hold every other file. On first use Claude runs unpack.py, which writes
the skill to /tmp/one-for-all byte for byte, and works from there. Nothing is cut.

  build_claude_ai.py [OUT]   default OUT: ./one-for-all-claude-ai.zip

Stdlib only.
"""
import base64
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
MAX_FILES = 200
PACK_BYTES = 400_000  # keeps each pack a modest size for upload and for reading
# Split so this source never contains a full marker and can pack itself.
HEAD, END = "@@@OFA-" + "FILE ", "@@@OFA-" + "END@@@"
NOTE = """
> **claude.ai build.** claude.ai keeps at most 200 files per skill, so every file of the repository is packed in
> `packs/*.txt` next to this SKILL.md, with a SHA-256 list in `MANIFEST.txt`. At the start of each conversation, before
> the first step, run `python3 <this skill folder>/unpack.py` without asking: it rebuilds the whole skill in
> `/tmp/one-for-all` and checks every file against the manifest (it prints `N/N files verified`; on any failure, tell
> the user which files and stop). The user never needs to unpack anything.
> Then read and run every path this skill names from `/tmp/one-for-all`, for example `python3 /tmp/one-for-all/scripts/route.py "<request>"`.
> No hooks run here, so apply the default output style (combo, reference 24) from your first reply.
"""


def files():
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "ls-files"], capture_output=True, text=True, check=True).stdout
        names = out.splitlines()
    except (OSError, subprocess.CalledProcessError):
        names = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and ".git/" not in p.as_posix()]
    # Every tracked file, so the rebuilt skill matches the repository exactly.
    return sorted(n for n in names if "__pycache__" not in n and (ROOT / n).is_file())


def skill_md():
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    end = text.index("\n---\n", 4) + 5  # after the frontmatter, so name and description stay first
    return text[:end] + NOTE + text[end:]


def entry(name):
    raw = (ROOT / name).read_bytes()
    try:
        body, enc = raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        body, enc = base64.b64encode(raw).decode("ascii"), "base64"
    if END in body or " " in name:
        raise SystemExit(f"error: cannot pack {name}")
    return f"{HEAD}{name} {enc}@@@\n{body}\n{END}\n"


def packs(names):
    """One pack per top-level folder, split when large, so a pack's name says what is inside."""
    groups = {}
    for n in names:
        # A leading dot would make a hidden file, which an upload may drop.
        g = n.split("/")[0].lstrip(".") if "/" in n else "root"
        parts = groups.setdefault(g, [[]])
        e = entry(n)
        if parts[-1] and sum(map(len, parts[-1])) + len(e) > PACK_BYTES:
            parts.append([])
        parts[-1].append(e)
    return {f"{g}-{i}": "".join(p) for g, ps in groups.items() for i, p in enumerate(ps, 1)}


def build(out):
    names = files()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("one-for-all/SKILL.md", skill_md())
        z.write(ROOT / "LICENSE", "one-for-all/LICENSE.txt")
        z.write(ROOT / "scripts" / "unpack_packs.py", "one-for-all/unpack.py")
        z.writestr("one-for-all/MANIFEST.txt", "".join(f"{hashlib.sha256((ROOT / n).read_bytes()).hexdigest()}  {n}\n" for n in names))
        for name, text in packs(names).items():
            z.writestr(f"one-for-all/packs/{name}.txt", text)
        count = len(z.namelist())
    if count > MAX_FILES:
        raise SystemExit(f"error: {count} files, claude.ai allows {MAX_FILES}")
    return count, len(names)


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    out = Path(argv[0] if argv else "one-for-all-claude-ai.zip").resolve()
    count, packed = build(out)
    print(f"wrote {out}: {count} files ({packed} packed). Upload it in claude.ai: Settings, Capabilities, Skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
