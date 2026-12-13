#!/usr/bin/env python3
"""npx installs from a cache folder that can vanish, so install.py --stable must copy the skill first."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fake_home import fake_env  # noqa: E402

sys.dont_write_bytecode = True
CLI = str(Path(__file__).resolve().parent.parent.parent / "scripts" / "install.py")


def run(home, *a):
    env = fake_env(home, OFA_NO_COMPANIONS="1")
    return subprocess.run([sys.executable, "-I", CLI, *a], capture_output=True, text=True, env=env)


class InstallPyTests(unittest.TestCase):
    def test_stable_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as h:
            r = run(h, "--stable", "--dry-run", "--claude")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("would copy", r.stdout)
            self.assertEqual(os.listdir(h), [])

    def test_stable_installs_skill_commands_and_hooks_into_copy(self):
        with tempfile.TemporaryDirectory() as h:
            r = run(h, "--stable", "--claude")
            self.assertEqual(r.returncode, 0, r.stderr)
            claude = Path(h, ".claude")
            self.assertTrue((claude / "skills" / "one-for-all" / "SKILL.md").is_file())
            self.assertGreater(len(list((claude / "commands").glob("ofa-*.md"))), 50)
            env = json.loads((claude / "settings.json").read_text(encoding="utf-8"))["env"]
            self.assertTrue(Path(env["OFA_SKILL_DIR"]).samefile(claude / "skills" / "one-for-all"))  # Windows may spell the folder TRIUNE~1
            # The npx path also leaves the Claude app chat upload, like the shell installers.
            self.assertTrue(Path(h, "one-for-all.zip").is_file(), r.stdout)


if __name__ == "__main__":
    unittest.main()
