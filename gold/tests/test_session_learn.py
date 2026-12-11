"""Session learning: corrections become lessons, recall is ranked and budgeted, secrets never stored."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEARN = ROOT / "scripts" / "session_learn.py"


class SessionLearnTest(unittest.TestCase):
    def run_learn(self, home, *args, stdin=""):
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home))
        return subprocess.run([sys.executable, str(LEARN), *args], input=stdin, capture_output=True,
                              text=True, env=env, cwd=home, timeout=60)

    def test_selftest(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_learn(d, "--selftest")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_capture_then_inject_after_repeats(self):
        with tempfile.TemporaryDirectory() as d:
            home = Path(d)
            rule = "Always run the linter before you commit in this repo."
            secret = "Never forget the key sk-ant-abcdefghijklmnopqrstuvwx1234 for this repo."
            for sid in ("s1", "s2", "s3"):
                t = home / f"{sid}.jsonl"
                t.write_text(json.dumps({"type": "user", "message": {"role": "user", "content": f"{rule} {secret}"}}) + "\n")
                self.run_learn(home, "capture", stdin=json.dumps({"transcript_path": str(t), "session_id": sid, "cwd": d}))
            out = self.run_learn(home, "inject").stdout
            self.assertIn("linter", out)
            store = (home / ".one-for-all" / "lessons.json").read_text()
            self.assertNotIn("sk-ant-", store)


if __name__ == "__main__":
    unittest.main()
