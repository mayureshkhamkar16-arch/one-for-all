"""Tests and self-tests never write to the developer's real home folder."""
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fake_home import fake_env  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SETS_HOME = re.compile(r"""\bHOME=|["']HOME["']\s*:|environ\[["']HOME["']\]\s*=""")


class HomeIsolationTests(unittest.TestCase):
    def test_whoever_fakes_home_fakes_userprofile_too(self):
        files = [f for d in ("gold/tests", "scripts") for f in (ROOT / d).rglob("*.py") if f != Path(__file__).resolve()]
        bad = [f"{f.relative_to(ROOT)}:{n}" for f in files
               for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1)
               if SETS_HOME.search(line) and "USERPROFILE" not in line]
        self.assertEqual(bad, [], "set USERPROFILE on the same line, or use fake_home.fake_env")

    def test_real_home_stays_empty(self):
        # "real" stands in for the developer's home, including a custom CLAUDE_CONFIG_DIR.
        with tempfile.TemporaryDirectory() as real, tempfile.TemporaryDirectory() as fake:
            outer = {"HOME": real, "USERPROFILE": real, "CLAUDE_CONFIG_DIR": str(Path(real, "custom"))}
            with mock.patch.dict(os.environ, outer):
                for script, args, env in (("install_hooks.py", [], fake_env(fake)), ("install_commands.py", [], fake_env(fake)),
                                          ("ofa_manage.py", ["--selftest"], None), ("session_learn.py", ["--selftest"], None),
                                          ("skill_finder.py", ["--selftest"], None)):
                    with self.subTest(script=script):
                        r = subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / script), *args], env=env,
                                           capture_output=True, text=True, timeout=120)
                        self.assertEqual(os.listdir(real), [], r.stdout + r.stderr)
            self.assertTrue(Path(fake, ".claude/settings.json").is_file())


if __name__ == "__main__":
    unittest.main()
