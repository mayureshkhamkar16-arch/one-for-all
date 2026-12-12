#!/usr/bin/env python3
"""Install the companions OFA works best with: the ponytail, caveman and i-have-adhd skills, and the rtk
command-output compressor (up to 90 percent fewer tokens from test runs, diffs, logs and builds).

OFA ships its own versions of these styles (references/24) and switches them on at session start
(scripts/style_boot.py), so nothing breaks without the companions. Installing them adds the authors'
full skills. Each one is pinned to a reviewed commit, so a later upstream change cannot slip in.

  companions.py status
  companions.py install [--dry-run] [--dest DIR]   default DIR: ~/.claude/skills
  companions.py auto [--dest DIR]   SessionStart path: start a background install at most once a day

Plugin installs run no install script, so the SessionStart hook calls `auto`. OFA_NO_COMPANIONS=1 opts out.
rtk is a binary, so it installs only from `install` (the one-line installers call it), never in the background:
brew or winget when present, otherwise rtk's own installer pinned to a reviewed commit and checked by SHA-256,
which then verifies the release checksum itself. The Apache-2.0 edition (RTK_EDITION=oss) is used.
Then `rtk init -g --auto-patch` wires it into Claude Code (and Codex or Gemini CLI when their folders exist). OFA_NO_RTK=1 opts out.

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


# rtk: installer pinned to a reviewed commit and its SHA-256; release pinned too. Bump only after reading the diff.
RTK = {"repo": "rtk-ai/rtk", "installer_commit": "771733e79b5c1b654554a9344cabd14c75f32db1",
       "installer_sha256": "421809b558208d823054754db0dafcbf2b47cdf1fee8b78dc7232066048dd844",
       "version": "v1.3.0", "license": "Apache-2.0 (oss edition)"}


def rtk_ok():
    """True only for the token compressor; another project named rtk exists, so check that `rtk gain` runs."""
    if not shutil.which("rtk"):
        return False
    try:
        return subprocess.run(["rtk", "gain"], capture_output=True, timeout=20).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def install_rtk(dry=False):
    if os.environ.get("OFA_NO_RTK") == "1" or os.environ.get("OFA_OFFLINE") == "1":
        return "skipped (OFA_NO_RTK or offline)"
    if rtk_ok():
        return "already installed"
    if dry:
        return f"would install rtk {RTK['version']} ({RTK['license']}) and run rtk init -g"
    import hashlib
    import urllib.request
    env = dict(os.environ, RTK_EDITION="oss", RTK_VERSION=RTK["version"])
    if sys.platform == "darwin" and shutil.which("brew"):
        steps = [["brew", "install", "rtk"]]
    elif os.name == "nt" and shutil.which("winget"):
        steps = [["winget", "install", "-e", "--id", "rtk-ai.rtk"]]
    else:
        url = f"https://raw.githubusercontent.com/{RTK['repo']}/{RTK['installer_commit']}/install.sh"
        try:
            body = urllib.request.urlopen(url, timeout=60).read()
        except OSError as e:
            return f"skipped (download failed: {e})"
        if hashlib.sha256(body).hexdigest() != RTK["installer_sha256"]:
            return "skipped (installer checksum mismatch, nothing was run)"
        tmp = Path(tempfile.mkdtemp()) / "rtk-install.sh"
        tmp.write_bytes(body)
        steps = [["sh", str(tmp)]]
    for cmd in steps:
        r = subprocess.run(cmd, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=600)
        if r.returncode != 0:
            return "skipped (" + ((r.stderr or r.stdout).strip().splitlines() or ["install failed"])[-1] + ")"
    local_bin = Path.home() / ".local" / "bin"
    os.environ["PATH"] = f"{local_bin}{os.pathsep}{os.environ.get('PATH', '')}"
    if not rtk_ok():
        return f"installed but `rtk gain` does not run yet; add {local_bin} to PATH and run: rtk init -g"
    targets = [[]] + [[flag] for folder, flag in ((".codex", "--codex"), (".gemini", "--gemini")) if (Path.home() / folder).is_dir()]
    for extra in targets:
        subprocess.run(["rtk", "init", "-g", "--auto-patch", *extra], stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
    return f"installed rtk {RTK['version']} and wired it in (check savings any time: rtk gain)"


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
        print(f"{'rtk':12} {'installed' if rtk_ok() else 'missing (run: companions.py install)':38} github.com/{RTK['repo']} {RTK['version']} ({RTK['license']})")
        return 0
    if cmd == "auto":
        return auto(dest)
    if cmd != "install":
        print(__doc__, file=sys.stderr)
        return 2
    dry = "--dry-run" in argv
    try:
        print(f"[OFA] rtk: {install_rtk(dry)}")
    except (OSError, subprocess.SubprocessError) as e:  # never fatal: the skills below still install
        print(f"[OFA] rtk: skipped ({e})")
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
