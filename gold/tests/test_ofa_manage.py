"""Every installed piece can be listed, repaired, trimmed to the core agent profile and uninstalled to a backup."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fake_home import fake_env  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
CLI = str(ROOT / "scripts" / "ofa_manage.py")


class OfaManageTests(unittest.TestCase):
    def test_selftest(self):
        r = subprocess.run([sys.executable, "-I", CLI, "--selftest"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_consult_names_mode_and_commands(self):
        r = subprocess.run([sys.executable, "-I", CLI, "consult", "make this slow api faster"], capture_output=True,
                           text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("ofa-speed", r.stdout)

    @unittest.skipUnless(shutil.which("bash"), "bash not available")
    def test_installer_records_and_core_profile(self):
        with tempfile.TemporaryDirectory() as h:
            env = fake_env(h, OFA_SRC=str(ROOT), OFA_NO_COMPANIONS="1", OFA_AGENTS="core")
            r = subprocess.run(["bash", str(ROOT / "quick-install.sh")], env=env, capture_output=True, text=True,
                               timeout=300)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertTrue(Path(h, ".one-for-all/install-state.json").is_file())
            self.assertIn("Agents profile: core", r.stdout)
            agents = {p.stem for p in Path(h, ".claude/agents").glob("*.md")}
            self.assertIn("security-master", agents)
            self.assertLess(len(agents), len(list((ROOT / "dist/claude-agents").glob("*.md"))))
            r = subprocess.run([sys.executable, "-I", str(Path(h, ".claude/skills/one-for-all/scripts/ofa_manage.py")),
                                "list"], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            # From the installed copy, which moves itself away.
            r = subprocess.run([sys.executable, "-I", str(Path(h, ".claude/skills/one-for-all/scripts/ofa_manage.py")),
                                "uninstall"], env=env, capture_output=True, text=True)
            self.assertEqual((r.returncode, r.stderr), (0, ""))
            self.assertFalse(Path(h, ".claude/skills/one-for-all").exists())
            settings = Path(h, ".claude/settings.json")  # OFA created it, so it goes; otherwise only OFA's lines go
            self.assertFalse(settings.exists() and "OFA_" in settings.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
