#!/usr/bin/env python3
"""Install the companion skills OFA works best with: ponytail, caveman, i-have-adhd.

OFA ships its own versions of these styles (references/24) and switches them on at session start
(scripts/style_boot.py), so nothing breaks without the companions. Installing them adds the authors'
full skills. Each one is pinned to a reviewed commit, so a later upstream change cannot slip in.

  companions.py status
  companions.py install [--dry-run] [--dest DIR]   default DIR: ~/.claude/skills
  companions.py auto [--dest DIR]   SessionStart path: start a background install at most once a day

Plugin installs run no install script, so the SessionStart hook calls `auto`. OFA_NO_COMPANIONS=1 opts out.

Network failures are reported and skipped, never fatal. OFA_OFFLINE=1 skips downloads. Stdlib plus git.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True

# name -> (repo, pinned commit, skill folder inside the repo, license). Bump a pin only after reading the diff.
COMPANIONS = {
    "ponytail": ("DietrichGebert/ponytail", "f8fbfb1044dcd7e59ca6c14c81a8e1e6667bf0b7", "skills/ponytail", "MIT"),
    "caveman": ("juliusbrussee/caveman", "c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97", "skills/caveman", "MIT or Apache-2.0"),
    "i-have-adhd": ("ayghri/i-have-adhd", "658a9d0ff51e087300d864d8fa3569426337f997", "skills/i-have-adhd", "MIT"),
}


def dest_dir(argv):
    if "--dest" in argv and argv.index("--dest") + 1 < len(argv):
        return Path(argv[argv.index("--dest") + 1]).expanduser()
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser() / "skills"  # Claude Code reads CLAUDE_CONFIG_DIR when set


def installed(dest, name):
    return (dest / name / "SKILL.md").is_file()


def fetch(repo, sha, sub, target):
    """Fetch exactly one pinned commit and copy its skill folder plus licenses to target."""
    with tempfile.TemporaryDirectory() as tmp:
        steps = [["git", "init", "-q", tmp],
                 ["git", "-C", tmp, "fetch", "-q", "--depth", "1", f"https://github.com/{repo}", sha],
                 ["git", "-C", tmp, "checkout", "-q", "FETCH_HEAD"]]
        for cmd in steps:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            if r.returncode != 0:
                return (r.stderr or r.stdout).strip().splitlines()[-1:] or ["git failed"]
        src = Path(tmp, sub)
        if not (src / "SKILL.md").is_file():
            return [f"{sub}/SKILL.md not found at {sha[:12]}"]
        shutil.copytree(src, target, ignore=shutil.ignore_patterns(".git"))
        for lic in Path(tmp).glob("LICENSE*"):
            shutil.copy2(lic, target / lic.name)
    return []


def auto(dest):
    """Never blocks the session: the download runs detached and logs to ~/.claude/.ofa-companions.log."""
    if os.environ.get("OFA_NO_COMPANIONS") == "1" or os.environ.get("OFA_OFFLINE") == "1" or not shutil.which("git"):
        return 0
    missing = [n for n in COMPANIONS if not installed(dest, n)]
    marker = dest.parent / ".ofa-companions-tried"
    if not missing or (marker.is_file() and time.time() - marker.stat().st_mtime < 86400):
        return 0
    dest.mkdir(parents=True, exist_ok=True)
    marker.touch()
    with open(dest.parent / ".ofa-companions.log", "a") as log:
        subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "install", "--dest", str(dest)],
                         stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)
    print(f"[OFA] Installing companion skills in the background: {', '.join(missing)}. "
          "They load next session; the OFA bundled styles are on now.")
    return 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, dest = argv[0], dest_dir(argv)
    if cmd == "status":
        for name, (repo, sha, _sub, lic) in COMPANIONS.items():
            state = "installed" if installed(dest, name) else "missing (OFA bundled version in use)"
            print(f"{name:12} {state:38} github.com/{repo} @ {sha[:12]} ({lic})")
        return 0
    if cmd == "auto":
        return auto(dest)
    if cmd != "install":
        print(__doc__, file=sys.stderr)
        return 2
    dry = "--dry-run" in argv
    missing = [n for n in COMPANIONS if not installed(dest, n)]
    if not missing:
        print("[OFA] companions: all installed")
        return 0
    if os.environ.get("OFA_OFFLINE") == "1" or not shutil.which("git"):
        print("[OFA] companions skipped (offline or no git); OFA bundled styles stay on. Later: python3 scripts/companions.py install")
        return 0
    for name in missing:
        repo, sha, sub, lic = COMPANIONS[name]
        if dry:
            print(f"[OFA][dry-run] would install {name} from github.com/{repo} @ {sha[:12]} ({lic}) -> {dest / name}")
            continue
        dest.mkdir(parents=True, exist_ok=True)
        try:
            err = fetch(repo, sha, sub, dest / name)
        except (OSError, subprocess.SubprocessError) as e:
            err = [str(e)]
        if err:
            shutil.rmtree(dest / name, ignore_errors=True)
            print(f"[OFA] {name}: skipped ({err[0]}); OFA bundled version stays on. Retry: python3 scripts/companions.py install")
        else:
            print(f"[OFA] {name}: installed from github.com/{repo} @ {sha[:12]} ({lic})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
