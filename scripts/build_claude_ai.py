#!/usr/bin/env python3
"""Build the claude.ai upload zip for one-for-all.

claude.ai refuses a skill zip with more than 200 files and drops archives inside it, and OFA has over 600
files. The upload holds SKILL.md (with a short note on top), LICENSE.txt, unpack.py, MANIFEST.txt (SHA-256
of every file), the most-read folders as real files (references, agents, then scripts and the rest while the
200 limit allows) and plain-text packs (packs/*.txt) holding everything else. At the start of a conversation
Claude runs unpack.py, which writes the whole skill to /tmp/one-for-all byte for byte and verifies it.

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
BUDGET = 192  # 8 files of headroom under the limit; today that fits every reference and agent as a real file
PACK_BYTES = 400_000  # keeps each pack a modest size for upload and for reading
# Split so this source never contains a full marker and can pack itself.
HEAD, END = "@@@OFA-" + "FILE ", "@@@OFA-" + "END@@@"
NOTE = """
> **Chat app build** (Claude, ChatGPT and Gemini skills). claude.ai keeps at most 200 files per skill. The most-read folders (`references/`, `agents/` and
> more) are real files next to this SKILL.md; every other file is plain text inside `packs/*.txt`, right after the line
> `@@@OFA-FILE <path> utf-8@@@`, and `MANIFEST.txt` lists the SHA-256 of all of them.
> If Claude Code has the full install (`~/.claude/skills/one-for-all/SKILL.md`, or the one-for-all plugin under
> `~/.claude/plugins/`), use that copy instead: skip the rest of this note and read every path from there.
> With code execution, at the start of each conversation and before the first step, run
> `python3 <this skill folder>/unpack.py` without asking: it rebuilds the whole skill in `/tmp/one-for-all` and checks
> every file against the manifest (it prints `N/N files verified`; on any failure, tell the user which files and stop).
> Then read and run every path this skill names from `/tmp/one-for-all`, for example
> `python3 /tmp/one-for-all/scripts/route.py "<request>"`. The user never needs to unpack anything.
> Without code execution, read the real files here and any other file from its pack.
> Commands work without any install: `/one-for-all <verb> <task>` runs `commands/ofa-<verb>.md`. In Claude Code on the
> user's own computer without the full install, after unpacking offer once to run `bash /tmp/one-for-all/install.sh` (adds
> the short `/ofa-*` commands, agents and hooks for good); run it only on a yes. Never offer it in a cloud session
> (`CLAUDE_CODE_REMOTE=true`), where the machine is thrown away after the session.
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


# Read most often, so shipped as real files: the skill browses normally and works even without code execution.
REAL_FIRST = ("agents/", "references/", "scripts/", "rules/", "knowledge/", "templates/", "hooks/")
FIXED = ("SKILL.md", "LICENSE.txt", "unpack.py", "MANIFEST.txt")


def packs(names):
    """Fill packs in path order up to PACK_BYTES each, so as few files as possible go to packs."""
    parts = [[]]
    for n in names:
        e = entry(n)
        if parts[-1] and sum(map(len, parts[-1])) + len(e) > PACK_BYTES:
            parts.append([])
        parts[-1].append(e)
    return {f"pack-{i:02d}": "".join(p) for i, p in enumerate(parts, 1) if p}


def split(names):
    """As many real files as the 200 limit allows, most-read first; the rest (and the original SKILL.md) packed."""
    real = [n for pre in REAL_FIRST for n in names if n.startswith(pre)]
    for k in range(len(real), -1, -1):
        chosen = set(real[:k])
        rest = [n for n in names if n not in chosen]
        packed = packs(rest)
        if len(FIXED) + k + len(packed) <= BUDGET:
            return real[:k], packed
    raise SystemExit("error: cannot fit the build in 200 files")


def build(out):
    names = files()
    real, packed = split(names)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("one-for-all/SKILL.md", skill_md())
        z.write(ROOT / "LICENSE", "one-for-all/LICENSE.txt")
        z.write(ROOT / "scripts" / "unpack_packs.py", "one-for-all/unpack.py")
        z.writestr("one-for-all/MANIFEST.txt", "".join(f"{hashlib.sha256((ROOT / n).read_bytes()).hexdigest()}  {n}\n" for n in names))
        for n in real:
            z.write(ROOT / n, f"one-for-all/{n}")
        for name, text in packed.items():
            z.writestr(f"one-for-all/packs/{name}.txt", text)
        count = len(z.namelist())
    if count > MAX_FILES:
        raise SystemExit(f"error: {count} files, claude.ai allows {MAX_FILES}")
    return count, len(names), len(real), len(packed)


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    out = Path(argv[0] if argv else "one-for-all-claude-ai.zip").resolve()
    count, total, real, packed = build(out)
    print(f"wrote {out}: {count} files ({real} real, {packed} packs) holding all {total} files. "
          "Upload it once in Claude (Settings, Capabilities, Skills), ChatGPT or Gemini (Skills, Create, Upload).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
