#!/usr/bin/env python3
"""Build the claude.ai upload zip for one-for-all.

claude.ai refuses a skill zip with more than 200 files, and OFA has about 500. The upload therefore holds
three files: SKILL.md (with a short note on top), LICENSE, and ofa-bundle.zip with the whole skill inside.
On first use Claude extracts the bundle to /tmp/one-for-all and works from there, so nothing is cut.

  build_claude_ai.py [OUT]   default OUT: ./one-for-all-claude-ai.zip

Stdlib only.
"""
import io
import subprocess
import sys
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
MAX_FILES = 200
# Not used on claude.ai: CI, the npm CLI, the website, Claude Code project files.
SKIP = (".github/", "cli/", "docs/", ".claude/", "package.json")
NOTE = """
> **claude.ai build.** claude.ai accepts at most 200 files per skill, so every other file of this skill is packed in
> `ofa-bundle.zip`, next to this SKILL.md. Before the first step that names a file under `agents/`, `references/`,
> `scripts/`, `rules/`, `templates/`, `knowledge/` or `hooks/`, extract it once (skip if `/tmp/one-for-all/SKILL.md` exists):
> `python3 -c "import sys, zipfile; zipfile.ZipFile(sys.argv[1]).extractall('/tmp/one-for-all')" <this skill folder>/ofa-bundle.zip`
> Then read and run every path this skill names from `/tmp/one-for-all`, for example `python3 /tmp/one-for-all/scripts/route.py "<request>"`.
> No hooks run here, so apply the default output style (combo, reference 24) from your first reply.
"""


def files():
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "ls-files"], capture_output=True, text=True, check=True).stdout
        names = out.splitlines()
    except (OSError, subprocess.CalledProcessError):
        names = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and ".git/" not in p.as_posix()]
    return sorted(n for n in names if not n.startswith(SKIP) and "__pycache__" not in n and (ROOT / n).is_file())


def skill_md():
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    end = text.index("\n---\n", 4) + 5  # after the frontmatter, so name and description stay first
    return text[:end] + NOTE + text[end:]


def build(out):
    bundle = io.BytesIO()
    names = files()
    with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as z:
        for n in names:
            z.write(ROOT / n, n)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("one-for-all/SKILL.md", skill_md())
        z.write(ROOT / "LICENSE", "one-for-all/LICENSE")
        z.writestr("one-for-all/ofa-bundle.zip", bundle.getvalue())
        count = len(z.namelist())
    if count > MAX_FILES:
        raise SystemExit(f"error: {count} files, claude.ai allows {MAX_FILES}")
    return count, len(names)


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    out = Path(argv[0] if argv else "one-for-all-claude-ai.zip").resolve()
    count, bundled = build(out)
    print(f"wrote {out}: {count} files ({bundled} inside ofa-bundle.zip). Upload it in claude.ai: Settings, Capabilities, Skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
