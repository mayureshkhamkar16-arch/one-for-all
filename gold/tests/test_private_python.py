"""A machine without Python gets a private copy that is checked before it is used; nothing else on it changes."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fake_home import fake_env  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SH = shutil.which("sh")
PINS = (ROOT / "scripts/python_pins.txt").read_text(encoding="utf-8")


@unittest.skipUnless(SH, "sh not available")
class PrivatePythonTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name, "my home")
        self.bin, self.scripts = Path(tmp.name, "bin"), Path(tmp.name, "scripts")
        for d in (self.home, self.bin, self.scripts):
            d.mkdir()
        for name in ("python3", "python", "py"):  # a machine whose only Pythons are store stubs
            self.script(self.bin / name, "exit 1")
        shutil.copy(ROOT / "scripts/get_python.sh", self.scripts)

    def script(self, path, body):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(f"#!/bin/sh\n{body}\n".encode())
        path.chmod(0o755)

    def run_sh(self, *args, **extra):
        env = fake_env(self.home, PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}", **extra)
        for k in ("OFA_PYTHON", "OFA_NO_PYTHON", "OFA_OFFLINE"):
            if k not in extra:
                env.pop(k, None)
        return subprocess.run([SH, *map(str, args)], env=env, capture_output=True, text=True)

    def pin_fake_build(self, digest=None):
        tree = Path(self.scripts, "build/python")
        real = Path(sys.executable).as_posix()
        for exe in ("bin/python3", "python.exe"):
            self.script(tree / exe, f'exec "{real}" "$@"')
        archive = self.scripts / "python.tar.gz"
        with tarfile.open(archive, "w:gz") as t:
            t.add(tree, "python")
        digest = digest or hashlib.sha256(archive.read_bytes()).hexdigest()
        targets = re.findall(r"^([\w-]+) [0-9a-f]{64} ", PINS, re.M)
        (self.scripts / "python_pins.txt").write_bytes("".join(f"{t} {digest} {archive.as_uri()}\n" for t in targets).encode())

    def test_pins_cover_every_system_from_one_release(self):
        rows = [line.split(" ") for line in PINS.splitlines() if not line.startswith("#")]
        want = {f"{a}-{o}" for a in ("x86_64", "aarch64")
                for o in ("pc-windows-msvc", "apple-darwin", "unknown-linux-gnu", "unknown-linux-musl")}
        self.assertEqual({r[0] for r in rows}, want)
        for target, digest, url in rows:
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
            self.assertTrue(url.startswith("https://github.com/astral-sh/python-build-standalone/releases/download/") and target in url, url)

    def test_missing_python_is_downloaded_checked_and_reused(self):
        self.pin_fake_build()
        r = self.run_sh(self.scripts / "get_python.sh")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn(".ofa-python/", r.stdout)
        again = self.run_sh(self.scripts / "get_python.sh", "--find")
        self.assertEqual((again.stdout, again.stderr), (r.stdout, ""))
        self.assertEqual([p.name for p in self.home.iterdir()], [".ofa-python"])

    def test_wrong_checksum_or_opt_out_installs_nothing(self):
        self.pin_fake_build(digest="0" * 64)
        r = self.run_sh(self.scripts / "get_python.sh")
        self.assertEqual((r.returncode, r.stdout), (1, ""))
        self.assertIn("checksum mismatch", r.stderr)
        self.pin_fake_build()
        for args, env in ((["--find"], {}), ([], {"OFA_NO_PYTHON": "1"}), ([], {"OFA_OFFLINE": "1"})):
            self.assertEqual(self.run_sh(self.scripts / "get_python.sh", *args, **env).returncode, 1)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_hooks_use_the_private_copy(self):
        exe = "python.exe" if os.name == "nt" else "bin/python3"
        self.script(self.home / ".ofa-python" / exe, 'echo "private $2"')
        (self.bin / "python3").unlink()
        env = fake_env(self.home, PATH=str(self.home), OFA_OFFLINE="1")
        env.pop("OFA_PYTHON", None)
        r = subprocess.run([SH, (ROOT / "hooks/py.sh").as_posix(), "ofa_hooks.py", "route"], env=env, capture_output=True, text=True)
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "private route"), r.stderr)

    def test_session_start_names_the_python_to_use(self):
        env_file = self.scripts / "session-env.sh"
        env = fake_env(self.home, PATH=str(self.home), OFA_NO_COMPANIONS="1", OFA_STYLE="combo", CLAUDE_ENV_FILE=str(env_file), OFA_PREFS_HOME=str(self.home))
        want = f'run "{Path(sys.executable).as_posix()}" instead'

        def hook(script, *args, stdin=""):
            return subprocess.run([sys.executable, str(ROOT / "scripts" / script), *args], input=stdin, env=env, cwd=self.home,
                                  capture_output=True, text=True, encoding="utf-8").stdout
        self.assertIn(want, hook("style_boot.py"))
        # Subagents do not see the session start, so one-for-all's own and everyone else's are told too.
        for agent in ("one-for-all:tdd-loop", "my-reviewer"):
            out = json.loads(hook("ofa_hooks.py", "agent-contract", stdin=json.dumps({"agent_type": agent})))
            self.assertIn(want, out["hookSpecificOutput"]["additionalContext"])
        # Claude Code runs this file before every Bash command, so a plain `python3` in any agent or workflow works.
        r = self.run_sh("-c", f'. "{env_file.as_posix()}"; python3 -c "import sys; print(sys.version_info[0], sys.argv[1])" "a b"')
        self.assertEqual(r.stdout.strip(), "3 a b", r.stderr)


if __name__ == "__main__":
    unittest.main()
