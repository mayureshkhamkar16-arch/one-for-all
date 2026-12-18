#!/usr/bin/env python3
"""Install the companions OFA works best with: the ponytail, caveman and i-have-adhd skills, and the rtk
command-output compressor (up to 90 percent fewer tokens from test runs, diffs, logs and builds).

OFA ships its own versions of these styles (references/24) and switches them on at session start
(scripts/style_boot.py), so nothing breaks without the companions. Installing them adds the authors'
full skills. Each one is pinned to a reviewed commit and checked by SHA-256, so a later upstream change cannot slip in.

  companions.py status
  companions.py install [--dry-run] [--dest DIR] [--rtk-hook]   default DIR: ~/.claude/skills
  companions.py auto [--dest DIR]   SessionStart path: start a background install at most once an hour
  companions.py rtk-hook on|off [--dry-run]   consent switch for `rtk init -g` (edits ~/.claude/settings.json)
  companions.py rtk-line            the one SessionStart line: "rtk active" or "rtk missing (fallback: token_saver)"
  companions.py uninstall [--dry-run] [--dest DIR]   undo exactly what this script installed

Plugin installs run no install script and a first install can be offline, so the SessionStart hook calls `auto` until
every companion is there. OFA_NO_COMPANIONS=1 opts out. A skill already installed as a plugin is not added twice.
rtk: the pinned release archive for this OS and CPU is downloaded, checked against its published SHA-256 and
unpacked to ~/.local/bin (on Windows the WindowsApps folder when only that one is on PATH; OFA_BIN_DIR overrides). Nothing else from upstream runs. The hook that rewrites shell
commands (`rtk init -g`) changes the global Claude Code settings, so it runs only with consent: --rtk-hook,
OFA_RTK_HOOK=1 or `rtk-hook on`; settings.json and CLAUDE.md are backed up to ~/.one-for-all/backup first.
Undo: `rtk-hook off` (runs `rtk init -g --uninstall`). OFA_NO_RTK=1 opts out of rtk entirely. When rtk is
missing, unsupported or blocked, OFA uses scripts/token_saver.py squeeze and every command still exits 0.
What was installed is recorded in ~/.one-for-all/companions.json so uninstall removes only that.

Network failures are reported and skipped, never fatal. OFA_OFFLINE=1 skips downloads. Downloads are tried
three times, then once with curl. Stdlib only.
"""
import hashlib
import http.client
import io
import json
import os
import platform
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


# rtk: one pinned release, the Apache-2.0 "oss" build, each archive checked against the SHA-256 published in that
# release's checksums.txt (read 2026-12-18). A platform with no entry stays on token_saver.py. Bump only after
# reading the release diff and copying the new checksums from the release page.
RTK = {"repo": "rtk-ai/rtk", "version": "v1.4.0", "license": "Apache-2.0 (oss edition)",
       "assets": {
           ("linux", "x86_64"): ("rtk-oss-x86_64-unknown-linux-musl.tar.gz", "73a40ba6c7a1c4d2dc92f59976dfb043203e52d714d20efc906297a254a7a838"),
           ("linux", "aarch64"): ("rtk-oss-aarch64-unknown-linux-musl.tar.gz", "0e36be83aaffe3e7d035547b5c7bd496c27c9b1d0956353ed47fcae39f9f3f08"),
           ("darwin", "x86_64"): ("rtk-oss-x86_64-apple-darwin.tar.gz", "30c5fb9f9a72008fc0b66788035157cce4d8ff27e8d48bc52ce135fdcc5a615e"),
           ("darwin", "aarch64"): ("rtk-oss-aarch64-apple-darwin.tar.gz", "a8914701b8b7406924b48f2427e819c79fc6e0a56c7f4ef871301cf4fe1b56cc"),
           ("windows", "x86_64"): ("rtk-oss-x86_64-pc-windows-msvc.zip", "21b784caca5ade58b7db59ef91cd57d6ba453fe16f4416d47351526b0f65ae37"),
       }}
MAX_ARCHIVE = 64 * 1024 * 1024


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


def home():
    return Path(os.environ.get("HOME") or os.environ.get("USERPROFILE") or Path.home())


def state_path():
    return home() / ".one-for-all" / "companions.json"


def load_state():
    try:
        return json.loads(state_path().read_text())
    except (OSError, ValueError):
        return {}


def save_state(st):
    state_path().parent.mkdir(parents=True, exist_ok=True)
    tmp = state_path().with_suffix(".tmp")
    tmp.write_text(json.dumps(st, indent=1))
    tmp.replace(state_path())


def rtk_target(system=None, machine=None):
    system = (system or sys.platform).lower()
    system = "windows" if system.startswith(("win", "cygwin", "msys")) else "darwin" if system.startswith("darwin") else "linux" if system.startswith("linux") else system
    machine = (machine or platform.machine()).lower()
    machine = {"amd64": "x86_64", "x64": "x86_64", "arm64": "aarch64"}.get(machine, machine)
    return RTK["assets"].get((system, machine)), f"{system}-{machine}"


def bin_dir():
    """~/.local/bin, or on Windows the WindowsApps folder when only that one is on PATH (it is by default)."""
    if os.environ.get("OFA_BIN_DIR"):
        return Path(os.environ["OFA_BIN_DIR"])
    local = home() / ".local" / "bin"
    apps = Path(os.environ.get("LOCALAPPDATA") or home() / "AppData" / "Local") / "Microsoft" / "WindowsApps"
    return apps if os.name == "nt" and not on_path(local) and on_path(apps) else local


def rtk_path():
    local = bin_dir() / ("rtk.exe" if os.name == "nt" else "rtk")
    return shutil.which("rtk") or (str(local) if local.is_file() else None)


def rtk_ok():
    """True only for the token compressor; another project named rtk exists, so check that `rtk gain` runs."""
    exe = rtk_path()
    if not exe:
        return False
    # `rtk gain` writes a history database; point every data/config root at a throwaway folder for the probe.
    with tempfile.TemporaryDirectory() as t:
        env = dict(os.environ, HOME=t, USERPROFILE=t, XDG_DATA_HOME=t, XDG_CONFIG_HOME=t, LOCALAPPDATA=t, APPDATA=t)
        try:
            return subprocess.run([exe, "gain"], capture_output=True, stdin=subprocess.DEVNULL, env=env,
                                  timeout=10).returncode == 0
        except (OSError, subprocess.SubprocessError):
            return False


def rtk_data_dirs():
    """Where rtk keeps its history and config (Rust `dirs` crate rules); removed only with a binary OFA installed."""
    h = home()
    if os.name == "nt":
        roots = [os.environ.get("LOCALAPPDATA") or h / "AppData" / "Local", os.environ.get("APPDATA") or h / "AppData" / "Roaming"]
    elif sys.platform == "darwin":
        roots = [h / "Library" / "Application Support", h / ".config"]
    else:
        roots = [os.environ.get("XDG_DATA_HOME") or h / ".local" / "share", os.environ.get("XDG_CONFIG_HOME") or h / ".config"]
    return [Path(r) / "rtk" for r in roots]


def extract_binary(name, data, want):
    """Return the bytes of the one regular file called `want` in the archive; links and other paths are ignored."""
    buf = io.BytesIO(data)
    if name.endswith(".zip"):
        with zipfile.ZipFile(buf) as z:
            hits = [i for i in z.infolist() if not i.is_dir() and i.filename.replace("\\", "/").split("/")[-1] == want]
            return z.read(hits[0]) if len(hits) == 1 else None
    with tarfile.open(fileobj=buf, mode="r:gz") as t:
        hits = [m for m in t.getmembers() if m.isreg() and m.name.split("/")[-1] == want]
        return t.extractfile(hits[0]).read() if len(hits) == 1 else None


def install_rtk(dry=False, fetch_url=None):
    if os.environ.get("OFA_NO_RTK") == "1" or os.environ.get("OFA_OFFLINE") == "1":
        return "skipped (OFA_NO_RTK or offline); token_saver.py squeeze stays on"
    if rtk_ok():
        return "already installed"
    asset, plat = rtk_target()
    if not asset:
        return f"no pinned rtk build for {plat}; token_saver.py squeeze stays on"
    name, digest = asset
    url = f"https://github.com/{RTK['repo']}/releases/download/{RTK['version']}/{name}"
    exe = bin_dir() / ("rtk.exe" if name.endswith(".zip") else "rtk")
    if dry:
        return f"would download {url}, check SHA-256 {digest[:12]}..., write {exe} ({RTK['license']}); hook stays off without consent"
    try:
        if fetch_url:
            with fetch_url(url, timeout=60) as r:
                data = r.read(MAX_ARCHIVE + 1)
        else:
            data = download(url)
    except (OSError, ValueError) as e:
        return f"not installed yet ({e}); the next session tries again and token_saver.py squeeze stays on"
    if len(data) > MAX_ARCHIVE or hashlib.sha256(data).hexdigest() != digest:
        return "skipped (checksum mismatch, nothing was written); token_saver.py squeeze stays on"
    try:
        body = extract_binary(name, data, exe.name)
    except (OSError, tarfile.TarError, zipfile.BadZipFile, EOFError):
        body = None
    if not body:
        return "skipped (archive does not hold exactly one rtk binary); token_saver.py squeeze stays on"
    exe.parent.mkdir(parents=True, exist_ok=True)
    tmp = exe.with_name(exe.name + ".ofa-tmp")
    tmp.write_bytes(body)
    tmp.chmod(0o755)
    tmp.replace(exe)
    st = load_state()
    st["rtk"] = {"path": str(exe), "sha256": hashlib.sha256(body).hexdigest(), "version": RTK["version"]}
    save_state(st)
    if not rtk_ok():
        return f"installed {exe} but `rtk gain` does not run (blocked by the OS or not on PATH); token_saver.py squeeze stays on"
    on_path = shutil.which("rtk") is not None
    return f"installed rtk {RTK['version']} at {exe}" + ("" if on_path else f" (add {exe.parent} to PATH to use it in your shell)")


def claude_dir():
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or home() / ".claude").expanduser()


def rtk_hook(on, dry=False):
    """Consent-only: `rtk init -g` edits the global Claude Code settings, so back them up first and record it."""
    st = load_state()
    settings = claude_dir() / "settings.json"
    hooked = settings.is_file() and "rtk hook" in settings.read_text(encoding="utf-8", errors="replace")
    if on and hooked:
        return "rtk hook already enabled"
    if not on and not st.get("rtk_hook"):
        return "rtk hook was not enabled by OFA; nothing to undo"
    exe = rtk_path()
    if not exe or not rtk_ok():
        return "rtk is not installed or does not run; hook left off (token_saver.py squeeze stays on)"
    if on and not shutil.which("rtk"):  # the hook calls `rtk` by name, so outside PATH it would fail on every command
        return f"{Path(exe).parent} is not on PATH; add it to PATH, then run: python3 scripts/companions.py rtk-hook on"
    cmd = [exe, "init", "-g", "--agent", "claude", "--auto-patch"] if on else [exe, "init", "-g", "--uninstall"]
    if dry:
        return "would back up settings.json and CLAUDE.md, then run: " + " ".join(cmd[1:]) if on else "would run: rtk init -g --uninstall"
    if on:
        bdir = home() / ".one-for-all" / "backup" / f"rtk-{time.strftime('%Y%m%d-%H%M%S')}"
        for f in (settings, claude_dir() / "CLAUDE.md"):
            if f.is_file():
                bdir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, bdir / f.name)
    try:
        r = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError) as e:
        return f"rtk init failed ({e}); settings unchanged by OFA"
    if r.returncode != 0:
        return "rtk init failed (" + ((r.stderr or r.stdout).strip().splitlines() or ["exit " + str(r.returncode)])[-1] + ")"
    if on:
        st["rtk_hook"] = {"enabled_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "backup": str(bdir)}
    else:
        st.pop("rtk_hook", None)
    save_state(st)
    return ("rtk hook enabled (backup: " + str(bdir) + "; undo: python3 scripts/companions.py rtk-hook off)") if on else "rtk hook removed (rtk init -g --uninstall)"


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
    want_rtk = os.environ.get("OFA_NO_RTK") != "1" and rtk_target()[0] is not None and not rtk_ok()
    marker = dest.parent / ".ofa-companions-tried"
    if not (missing or want_rtk) or (marker.is_file() and time.time() - marker.stat().st_mtime < 3600):
        return 0
    dest.mkdir(parents=True, exist_ok=True)
    marker.touch()
    with open(dest.parent / ".ofa-companions.log", "a", encoding="utf-8") as log:
        subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "install", "--dest", str(dest)],
                         stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True,
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    if missing:  # rtk has its own single SessionStart line (rtk-line)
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
    if cmd == "rtk-line":
        print("[OFA] rtk active" if rtk_ok() else "[OFA] rtk missing (fallback: token_saver)")
        return 0
    if cmd == "rtk-hook":
        if len(argv) < 2 or argv[1] not in ("on", "off"):
            print("usage: companions.py rtk-hook on|off [--dry-run]", file=sys.stderr)
            return 2
        print(f"[OFA] {rtk_hook(argv[1] == 'on', '--dry-run' in argv)}")
        return 0
    if cmd == "uninstall":
        return uninstall(dest, "--dry-run" in argv)
    if cmd != "install":
        print(__doc__, file=sys.stderr)
        return 2
    dry = "--dry-run" in argv
    try:
        print(f"[OFA] rtk: {install_rtk(dry)}")
        if "--rtk-hook" in argv or os.environ.get("OFA_RTK_HOOK") == "1":
            print(f"[OFA] rtk: {rtk_hook(True, dry)}")
        elif rtk_ok() and not load_state().get("rtk_hook"):
            print("[OFA] rtk: hook not enabled (it edits ~/.claude/settings.json). Enable: python3 scripts/companions.py rtk-hook on")
    except (OSError, subprocess.SubprocessError) as e:  # never fatal: the skills below still install
        print(f"[OFA] rtk: not installed yet ({e}); the next session tries again and token_saver.py squeeze stays on")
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
            st = load_state()
            st.setdefault("skills", {})[name] = str(dest / name)
            save_state(st)
            print(f"[OFA] {name}: installed from github.com/{repo} @ {sha[:12]} ({lic})")
    return 0


def uninstall(dest, dry=False):
    """Remove only what this script recorded: the hook it enabled, the rtk binary it wrote (if unchanged), its skills."""
    st, say = load_state(), ("would remove" if dry else "removed")
    if st.get("rtk_hook"):
        print(f"[OFA] rtk: {rtk_hook(False, dry)}")
    rtk = st.get("rtk")
    if rtk and Path(rtk["path"]).is_file():
        same = hashlib.sha256(Path(rtk["path"]).read_bytes()).hexdigest() == rtk["sha256"]
        if same and not dry:
            Path(rtk["path"]).unlink()
        print(f"[OFA] rtk: {say if same else 'kept (changed since install)'} {rtk['path']}")
        for d in rtk_data_dirs() if same else []:
            if d.is_dir():
                if not dry:
                    shutil.rmtree(d, ignore_errors=True)
                print(f"[OFA] rtk: {say} its data folder {d}")
    for name, path in st.get("skills", {}).items():
        if Path(path).is_dir():
            if not dry:
                shutil.rmtree(path, ignore_errors=True)
            print(f"[OFA] {name}: {say} {path}")
    for f in (dest.parent / ".ofa-companions-tried", dest.parent / ".ofa-companions.log"):
        if f.exists() and not dry:
            f.unlink()
    if not dry and state_path().exists():
        state_path().unlink()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
