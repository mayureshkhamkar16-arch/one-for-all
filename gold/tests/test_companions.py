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

    def test_auto_is_silent_when_opted_out_installed_or_tried_today(self):
        with tempfile.TemporaryDirectory() as d:
            skills = Path(d) / "skills"
            self.assertEqual(self.run_cmd("auto", "--dest", str(skills), OFA_NO_COMPANIONS="1").stdout, "")
            for name in ("ponytail", "caveman", "i-have-adhd"):
                (skills / name).mkdir(parents=True)
                (skills / name / "SKILL.md").write_text("x")
            self.assertEqual(self.run_cmd("auto", "--dest", str(skills)).stdout, "")
            (skills / "caveman" / "SKILL.md").unlink()
            (Path(d) / ".ofa-companions-tried").touch()
            self.assertEqual(self.run_cmd("auto", "--dest", str(skills)).stdout, "")


if __name__ == "__main__":
    unittest.main()
