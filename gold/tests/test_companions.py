import os, subprocess, sys, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "companions.py"


class CompanionsTest(unittest.TestCase):
    def run_cmd(self, *args, **env):
        e = {**os.environ, **env}
        return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=e)

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_cmd("install", "--dry-run", "--dest", d)
            self.assertEqual(r.returncode, 0)
            self.assertIn("ponytail", r.stdout)
            self.assertEqual(os.listdir(d), [])

    def test_offline_skips_without_failing(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_cmd("install", "--dest", d, OFA_OFFLINE="1")
            self.assertEqual(r.returncode, 0)
            self.assertEqual(os.listdir(d), [])


if __name__ == "__main__":
    unittest.main()
