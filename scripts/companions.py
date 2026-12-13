#!/usr/bin/env python3
"""Install the companions OFA works best with: the ponytail, caveman and i-have-adhd skills, and the rtk
command-output compressor (up to 90 percent fewer tokens from test runs, diffs, logs and builds).

OFA ships its own versions of these styles (references/24) and switches them on at session start
(scripts/style_boot.py), so nothing breaks without the companions. Installing them adds the authors'
full skills. Each one is pinned to a reviewed commit and checked by SHA-256, so a later upstream change cannot slip in.

  companions.py status
  companions.py install [--dry-run] [--dest DIR]   default DIR: ~/.claude/skills
  companions.py auto [--dest DIR]   SessionStart path: start a background install at most once an hour

Plugin installs run no install script and a first install can be offline, so the SessionStart hook calls `auto` until
every companion is there. OFA_NO_COMPANIONS=1 opts out. A skill already installed as a plugin is not added twice.
rtk is a binary: on Windows the pinned release zip checked by SHA-256, on macOS Homebrew when present, otherwise rtk's
own installer pinned to a reviewed commit and checked by SHA-256, which then verifies the release checksum itself.
The zip and the installer give the Apache-2.0 edition (RTK_EDITION=oss).
Then `rtk init -g --auto-patch` wires it into Claude Code (and Codex or Gemini CLI when their folders exist). OFA_NO_RTK=1 opts out.

Network failures are reported and skipped, never fatal. OFA_OFFLINE=1 skips downloads. Downloads are tried
three times, then once with curl. Stdlib only.
"""
import hashlib
import http.client
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True

# name -> (repo, pinned commit, SHA-256 of the skill's files, see digest(), license). Bump a pin only after reading the diff.
COMPANIONS = {
    "ponytail": ("DietrichGebert/ponytail", "5cc61361772831d090f2f4c37129580d3be692ff", "56d72677aca02689ac89bd48734e8c19b40ab86716d1257eaf5f1238b43cda6b", "MIT"),
    "caveman": ("juliusbrussee/caveman", "c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97", "b51af74aacdadbc3c2d6bb79f05db58dc521854b87f7ffabd48faf286a81ed31", "MIT or Apache-2.0"),
    "i-have-adhd": ("ayghri/i-have-adhd", "658a9d0ff51e087300d864d8fa3569426337f997", "ed8a5a24b2cdcb2097e582aea04729f82bef426401428f0a0bf5364606ca793d", "MIT"),
}


# rtk: installer pinned to a reviewed commit and its SHA-256; release pinned too. Bump only after reading the diff.
RTK = {"repo": "rtk-ai/rtk", "installer_commit": "771733e79b5c1b654554a9344cabd14c75f32db1",
       "installer_sha256": "421809b558208d823054754db0dafcbf2b47cdf1fee8b78dc7232066048dd844",
       "windows_zip": "rtk-oss-x86_64-pc-windows-msvc.zip",
       "windows_sha256": "dafffdafcaf7213a5ce125e5d1ffe17207ce93bbb7b69214199b0bef11dc1341",
       "version": "v1.3.0", "license": "Apache-2.0 (oss edition)"}


def download(url):
    """Three tries, then curl: python.org builds on macOS can lack CA certificates, and some proxies only suit curl."""
    error = None
    for wait in (0, 2, 5):
        time.sleep(wait)  # ofa-speed: ok retries of one download must run one after another
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read()
        except (OSError, http.client.HTTPException) as e:
            error = e
    if shutil.which("curl"):
        r = subprocess.run(["curl", "-fsSL", url], stdin=subprocess.DEVNULL, capture_output=True, timeout=300)
        if r.returncode == 0:
            return r.stdout
    raise OSError(f"download failed: {error}")


def on_path(folder):
    return os.path.normcase(str(folder)) in {os.path.normcase(p.rstrip("\\/")) for p in os.environ.get("PATH", "").split(os.pathsep)}


def rtk_folder():
    """~/.local/bin, or on Windows the WindowsApps folder when only that one is on PATH (it is by default)."""
    local = Path.home() / ".local" / "bin"
    apps = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local") / "Microsoft" / "WindowsApps"
    return apps if os.name == "nt" and not on_path(local) and on_path(apps) else local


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
        settings = dest_dir([]).parent / "settings.json"
        wired = settings.is_file() and "rtk" in settings.read_text(encoding="utf-8", errors="replace")
        return "already installed" if wired or dry else wire_rtk()
    if dry:
        return f"would install rtk {RTK['version']} ({RTK['license']}) and run rtk init -g"
    folder = rtk_folder()
    if not (folder / ("rtk.exe" if os.name == "nt" else "rtk")).is_file():
        if not (sys.platform == "darwin" and shutil.which("brew") and run_quiet(["brew", "install", "rtk"])):
            error = install_rtk_windows(folder) if os.name == "nt" else install_rtk_unix()
            if error:
                return f"not installed yet ({error}); the next session tries again"
    if not rtk_ok():
        if not on_path(folder):  # a hook that calls a program outside PATH would fail on every command, so it is not wired in yet
            return f"downloaded to {folder}, which is not on PATH; add that folder to PATH and run the installer again"
        return f"downloaded to {folder}, but `rtk gain` does not run on this computer, so it is not wired in"
    return wire_rtk()


def run_quiet(cmd, **env):
    r = subprocess.run(cmd, env={**os.environ, **env}, stdin=subprocess.DEVNULL, capture_output=True, text=True, errors="replace", timeout=600)
    return r.returncode == 0


def install_rtk_windows(folder):
    body = download(f"https://github.com/{RTK['repo']}/releases/download/{RTK['version']}/{RTK['windows_zip']}")
    if hashlib.sha256(body).hexdigest() != RTK["windows_sha256"]:
        return "checksum mismatch, nothing was installed"
    folder.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(body)) as z:
        (folder / "rtk.exe").write_bytes(z.read("rtk.exe"))
    return ""


def install_rtk_unix():
    body = download(f"https://raw.githubusercontent.com/{RTK['repo']}/{RTK['installer_commit']}/install.sh")
    if hashlib.sha256(body).hexdigest() != RTK["installer_sha256"]:
        return "installer checksum mismatch, nothing was run"
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp, "rtk-install.sh")
        script.write_bytes(body)
        return "" if run_quiet(["sh", str(script)], RTK_EDITION="oss", RTK_VERSION=RTK["version"]) else "rtk's own installer failed"


def wire_rtk():
    targets = [[]] + [[flag] for folder, flag in ((".codex", "--codex"), (".gemini", "--gemini")) if (Path.home() / folder).is_dir()]
    if not all([run_quiet(["rtk", "init", "-g", "--auto-patch", *extra]) for extra in targets]):
        return "installed, but `rtk init -g` failed; run it yourself to see why"
    return f"installed rtk {RTK['version']} and wired it in (check savings any time: rtk gain)"


def dest_dir(argv):
    if "--dest" in argv and argv.index("--dest") + 1 < len(argv):
        return Path(argv[argv.index("--dest") + 1]).expanduser()
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser() / "skills"  # Claude Code reads CLAUDE_CONFIG_DIR when set


def installed(dest, name):
    """As a skill folder, or as a Claude Code plugin of the same name (a second copy would load the skill twice)."""
    if (dest / name / "SKILL.md").is_file():
        return True
    try:
        plugins = json.loads((dest.parent / "plugins" / "installed_plugins.json").read_text(encoding="utf-8"))["plugins"]
        return any(key.split("@")[0] == name for key in plugins)
    except (OSError, ValueError, KeyError, TypeError):
        return False


def digest(files):
    """SHA-256 over the sorted paths and contents of a skill folder."""
    h = hashlib.sha256()
    for path in sorted(files):
        h.update(f"{path}\0{len(files[path])}\0".encode())
        h.update(files[path])
    return h.hexdigest()


def fetch(name, target):
    """Download one pinned commit and write its skill folder plus the licenses to target. Returns an error or ''."""
    repo, sha, want, _lic = COMPANIONS[name]
    skill, licenses = {}, {}
    with tarfile.open(fileobj=io.BytesIO(download(f"https://codeload.github.com/{repo}/tar.gz/{sha}"))) as tar:
        for member in tar:
            path = member.name.partition("/")[2]  # drop the <repo>-<commit> folder
            if member.isfile() and path.startswith(f"skills/{name}/"):
                skill[path[len(f"skills/{name}/"):]] = tar.extractfile(member).read()
            elif member.isfile() and path.startswith("LICENSE") and "/" not in path:
                licenses[path] = tar.extractfile(member).read()
    if digest(skill) != want:
        return "checksum mismatch, nothing was installed"
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent.parent) as tmp:  # moved into place whole, so no half-written skill
        for path, body in {**licenses, **skill}.items():
            out = Path(tmp, name, path)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(body)
        shutil.rmtree(target, ignore_errors=True)
        shutil.move(str(Path(tmp, name)), str(target))
    return ""


def auto(dest):
    """Never blocks the session: the download runs detached and logs to ~/.claude/.ofa-companions.log."""
    if os.environ.get("OFA_NO_COMPANIONS") == "1" or os.environ.get("OFA_OFFLINE") == "1":
        return 0
    missing = [n for n in COMPANIONS if not installed(dest, n)]
    if os.environ.get("OFA_NO_RTK") != "1" and not shutil.which("rtk"):
        missing.append("rtk")
    marker = dest.parent / ".ofa-companions-tried"
    if not missing or (marker.is_file() and time.time() - marker.stat().st_mtime < 3600):
        return 0
    dest.mkdir(parents=True, exist_ok=True)
    marker.touch()
    with open(dest.parent / ".ofa-companions.log", "a", encoding="utf-8") as log:
        subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "install", "--dest", str(dest)],
                         stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True,
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    print(f"[OFA] Installing companions in the background: {', '.join(missing)}. "
          "They load next session; the OFA bundled styles are on now.")
    return 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, dest = argv[0], dest_dir(argv)
    if cmd == "status":
        for name, (repo, sha, _digest, lic) in COMPANIONS.items():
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
        print(f"[OFA] rtk: not installed yet ({e}); the next session tries again")
    missing = [n for n in COMPANIONS if not installed(dest, n)]
    if not missing:
        print("[OFA] companions: all installed")
        return 0
    if os.environ.get("OFA_OFFLINE") == "1":
        print("[OFA] companions skipped (OFA_OFFLINE=1); OFA bundled styles stay on. Later: python3 scripts/companions.py install")
        return 0
    for name in missing:
        repo, sha, _digest, lic = COMPANIONS[name]
        if dry:
            print(f"[OFA][dry-run] would install {name} from github.com/{repo} @ {sha[:12]} ({lic}) -> {dest / name}")
            continue
        try:
            error = fetch(name, dest / name)
        except (OSError, subprocess.SubprocessError, tarfile.TarError) as e:
            error = str(e)
        if error:
            print(f"[OFA] {name}: not installed yet ({error}); the next session tries again and the OFA bundled version stays on")
        else:
            print(f"[OFA] {name}: installed from github.com/{repo} @ {sha[:12]} ({lic})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
