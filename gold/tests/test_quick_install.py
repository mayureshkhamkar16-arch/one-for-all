"""The one-line installer puts the full skill in Claude Code and in every other AI tool it finds, and never leaves a backup inside a skills folder."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SKILL_DIRS = (".claude/skills", ".agents/skills", ".cursor/skills", ".copilot/skills", ".config/opencode/skills")


@unittest.skipUnless(shutil.which("bash"), "bash not available")
class QuickInstallTests(unittest.TestCase):
    def run_install(self, home):
        env = dict(os.environ, HOME=home, OFA_SRC=str(ROOT), OFA_NO_COMPANIONS="1")
        return subprocess.run(["bash", str(ROOT / "quick-install.sh")], env=env, capture_output=True, text=True, timeout=300)

    def test_installs_for_every_tool_found(self):
        with tempfile.TemporaryDirectory() as h:
            for d in (".codex", ".gemini", ".cursor", ".copilot", ".config/opencode", ".claude/skills/one-for-all.bak"):
                Path(h, d).mkdir(parents=True)
            Path(h, ".claude/skills/one-for-all").mkdir()
            Path(h, ".claude/skills/one-for-all/SKILL.md").write_text("old\n")
            r = self.run_install(h)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            for d in SKILL_DIRS:
                skills = Path(h, d)
                self.assertEqual(sorted(p.name for p in skills.iterdir()), ["one-for-all"], d)
                self.assertTrue((skills / "one-for-all/scripts/speed.py").is_file(), d)
                self.assertFalse((skills / "one-for-all/.git").exists(), d)
            self.assertEqual(len(list(Path(h, ".codex/agents").glob("*.toml"))), len(list((ROOT / "dist/codex-agents").glob("*.toml"))))
            self.assertEqual(Path(h, ".ofa-backup/claude/one-for-all/SKILL.md").read_text(), "old\n")
            self.assertTrue(Path(h, ".ofa-backup/claude/one-for-all.bak").is_dir())
            self.assertTrue(Path(h, ".claude/commands/ofa-speed.md").is_file())
            self.assertIn("Codex/Gemini-CLI Cursor Copilot OpenCode", r.stdout)
            self.assertEqual(self.run_install(h).returncode, 0)

    def test_claude_only_machine_gets_no_other_folders(self):
        with tempfile.TemporaryDirectory() as h:
            r = self.run_install(h)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertTrue(Path(h, ".claude/skills/one-for-all/SKILL.md").is_file())
            for d in (".agents", ".cursor", ".copilot", ".config"):
                self.assertFalse(Path(h, d).exists(), d)
            self.assertIn("no other AI tool found", r.stdout)


if __name__ == "__main__":
    unittest.main()
