"""The one-line installer puts the full skill in Claude Code and in every other AI tool it finds, and never leaves a backup inside a skills folder."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fake_home import fake_env  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
SKILL_DIRS = (".claude/skills", ".agents/skills", ".cursor/skills", ".copilot/skills", ".config/opencode/skills",
              ".qwen/skills", ".hermes/skills")


@unittest.skipUnless(shutil.which("bash"), "bash not available")
class QuickInstallTests(unittest.TestCase):
    def assert_loads_once(self, claude):
        # Claude Code also loads a skills folder that holds this manifest as a plugin: every command, agent and hook twice.
        self.assertFalse((claude / "skills/one-for-all/.claude-plugin/plugin.json").exists())
        self.assertTrue((claude / "skills/one-for-all/.codex-plugin/plugin.json").is_file())  # the scripts read the version here
        self.assertEqual(len(list((claude / "skills").rglob("SKILL.md"))), 1)

    def run_install(self, home, **extra):
        env = fake_env(home, OFA_SRC=str(ROOT), OFA_NO_COMPANIONS="1", **extra)
        return subprocess.run(["bash", str(ROOT / "quick-install.sh")], env=env, capture_output=True, text=True, timeout=300)

    def test_installs_for_every_tool_found(self):
        with tempfile.TemporaryDirectory() as h:
            for d in ("Downloads", ".codex", ".gemini", ".cursor", ".copilot", ".config/opencode", ".qwen", ".hermes", ".kimi-code",
                      ".claude/skills/one-for-all.bak"):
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
                # OpenCode searches hidden folders too and then loads the short Codex plugin entry instead of the skill.
                self.assertEqual([p.parent.name for p in skills.rglob("SKILL.md")], ["one-for-all"], d)
                self.assertTrue((skills / "one-for-all/SKILL.md").is_file(), d)
            self.assertEqual(len(list(Path(h, ".codex/agents").glob("*.toml"))), len(list((ROOT / "dist/codex-agents").glob("*.toml"))))
            self.assertEqual(Path(h, ".ofa-backup/claude/one-for-all/SKILL.md").read_text(), "old\n")
            self.assertTrue(Path(h, ".ofa-backup/claude/one-for-all.bak").is_dir())
            self.assertTrue(Path(h, ".claude/commands/ofa-speed.md").is_file())
            self.assertIn("tools: claude-code codex gemini copilot qwen cursor opencode hermes agent-skills\n", r.stdout)
            self.assertTrue(Path(h, ".qwen/commands/ofa-go.md").is_file())
            # The Claude app chat gets the same skill from one upload of the zip the installer leaves behind.
            chat = Path(h, "Downloads/one-for-all.zip")
            self.assertTrue(chat.is_file(), r.stdout)
            self.assertRegex(r.stdout, r"upload \S.*Downloads/one-for-all\.zip")
            with zipfile.ZipFile(chat) as z:
                self.assertLessEqual(len(z.namelist()), 200)
                self.assertIn("one-for-all/MANIFEST.txt", z.namelist())
                self.assertIn("  .claude-plugin/plugin.json", z.read("one-for-all/MANIFEST.txt").decode())
            self.assert_loads_once(Path(h, ".claude"))
            self.assertEqual(self.run_install(h).returncode, 0)
            self.assert_loads_once(Path(h, ".claude"))

    def test_claude_config_dir_is_where_everything_goes(self):
        # Claude Code reads CLAUDE_CONFIG_DIR when set; an install to ~/.claude would then load nothing.
        with tempfile.TemporaryDirectory() as h:
            c = Path(h, "custom")
            r = self.run_install(h, CLAUDE_CONFIG_DIR=str(c))
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertTrue((c / "skills/one-for-all/SKILL.md").is_file())
            self.assertTrue((c / "commands/ofa-go.md").is_file())
            self.assertEqual(len(list((c / "agents").glob("*.md"))), len(list((ROOT / "dist/claude-agents").glob("*.md"))))
            self.assertIn("__ofa__", (c / "settings.json").read_text())
            self.assertFalse(Path(h, ".claude").exists())
            self.assert_loads_once(c)
            env = fake_env(h, CLAUDE_CONFIG_DIR=str(c))
            out = subprocess.run(["python3", str(c / "skills/one-for-all/scripts/ofa_manage.py"), "list"], env=env,
                                 capture_output=True, text=True, timeout=120).stdout
            self.assertNotIn("missing", out)
            self.assertIn("installed", out)

    def test_agents_skills_tools_alone_get_the_shared_folder(self):
        # Kimi Code, OpenClaw, CodeBuddy and Qoder read ~/.agents/skills even with no Codex or Gemini CLI present.
        with tempfile.TemporaryDirectory() as h:
            Path(h, ".openclaw").mkdir()
            r = self.run_install(h)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertTrue(Path(h, ".agents/skills/one-for-all/SKILL.md").is_file())
            self.assertIn("tools: claude-code agent-skills\n", r.stdout)

    def test_claude_only_machine_gets_no_other_folders(self):
        with tempfile.TemporaryDirectory() as h:
            r = self.run_install(h)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertTrue(Path(h, ".claude/skills/one-for-all/SKILL.md").is_file())
            for d in (".agents", ".cursor", ".copilot", ".config"):
                self.assertFalse(Path(h, d).exists(), d)
            self.assertIn("tools: claude-code\n", r.stdout)
            self.assertTrue(Path(h, "one-for-all.zip").is_file())  # no Downloads folder: the zip goes to home

    def test_clone_install_sh_is_as_complete_as_one_line(self):
        # An AI that clones the repo and runs ./install.sh (even as root) must get everything, not only the skill.
        with tempfile.TemporaryDirectory() as h:
            Path(h, ".codex").mkdir()
            clone = Path(h, ".claude/skills/one-for-all")
            shutil.copytree(ROOT, clone, ignore=shutil.ignore_patterns("__pycache__", ".ofa", "reports"))
            env = fake_env(h, OFA_NO_COMPANIONS="1")
            r = subprocess.run(["bash", str(clone / "install.sh")], env=env, capture_output=True, text=True, timeout=300)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertTrue((clone / "SKILL.md").is_file())
            self.assertEqual(sorted(p.name for p in Path(h, ".claude/skills").iterdir()), ["one-for-all"])
            self.assertEqual(len(list(Path(h, ".claude/agents").glob("*.md"))), len(list((ROOT / "dist/claude-agents").glob("*.md"))))
            self.assertEqual(len(list(Path(h, ".claude/commands").glob("ofa-*.md"))), len(list((ROOT / "commands").glob("ofa-*.md"))))
            self.assertIn("speed.py", Path(h, ".claude/settings.json").read_text())
            self.assertTrue(Path(h, ".agents/skills/one-for-all/scripts/speed.py").is_file())
            self.assertFalse(Path(h, ".agents/skills/one-for-all/.git").exists())
            self.assert_loads_once(Path(h, ".claude"))

    def test_npx_install_loads_once(self):
        for extra in ([], ["--project"]):
            with self.subTest(extra=extra), tempfile.TemporaryDirectory() as h:
                app = Path(h, "app")
                app.mkdir()
                r = subprocess.run([sys.executable, str(ROOT / "scripts/install.py"), "--stable", "--claude", *extra, *([str(app)] if extra else [])],
                                   env=fake_env(h, OFA_NO_COMPANIONS="1"), capture_output=True, text=True, timeout=300)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertTrue(((app if extra else Path(h)) / ".claude/commands/ofa-go.md").is_file())
                self.assert_loads_once(Path(h, ".claude"))

    def test_no_python_install_loads_once(self):
        with tempfile.TemporaryDirectory() as h:
            stubs = Path(h, "stubs")
            stubs.mkdir()
            for name in ("python3", "python", "py"):
                (stubs / name).write_bytes(b"#!/bin/sh\nexit 1\n")
                (stubs / name).chmod(0o755)
            r = self.run_install(h, OFA_NO_PYTHON="1", PATH=f"{stubs}{os.pathsep}{os.environ['PATH']}")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("NOT INSTALLED: no Python", r.stdout)
            self.assert_loads_once(Path(h, ".claude"))

    def test_uninstall_leaves_the_home_folder_as_it_was(self):
        with tempfile.TemporaryDirectory() as h:
            Path(h, ".gemini").mkdir()
            Path(h, ".claude").mkdir()
            Path(h, ".claude/settings.json").write_text('{"theme": "mine"}')
            before = sorted(str(p) for p in Path(h).rglob("*"))
            self.assertEqual(self.run_install(h).returncode, 0)
            env = dict(os.environ, HOME=h, USERPROFILE=h)
            r = subprocess.run(["bash", str(ROOT / "quick-install.sh"), "--uninstall"], env=env, capture_output=True,
                               text=True, timeout=300)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual(sorted(str(p) for p in Path(h).rglob("*")), before)
            self.assertEqual(Path(h, ".claude/settings.json").read_text(), '{"theme": "mine"}')

    def test_dry_run_writes_nothing_and_bad_versions_stop_early(self):
        with tempfile.TemporaryDirectory() as h:
            Path(h, ".qwen").mkdir()
            r = self.run_install(h, OFA_PROFILE="standard")
            env = dict(os.environ, HOME=h, USERPROFILE=h, OFA_SRC=str(ROOT))
            with tempfile.TemporaryDirectory() as h2:
                Path(h2, ".qwen").mkdir()
                env["HOME"] = h2
                d = subprocess.run(["bash", str(ROOT / "quick-install.sh"), "--dry-run"], env=env, capture_output=True,
                                   text=True, timeout=120)
                self.assertEqual(d.returncode, 0, d.stderr)
                self.assertEqual([p.name for p in Path(h2).iterdir()], [".qwen"])
                self.assertIn("ofa-go.md", d.stdout)
                self.assertIn("hook SessionStart", d.stdout)
                bad = subprocess.run(["bash", str(ROOT / "quick-install.sh")], env=dict(env, OFA_VERSION="v3.7.0/../x"),
                                     capture_output=True, text=True, timeout=60)
                self.assertEqual(bad.returncode, 2, bad.stderr)
            self.assertEqual(r.returncode, 0)

    def test_profile_off_installs_no_hooks(self):
        with tempfile.TemporaryDirectory() as h:
            env = fake_env(h, OFA_SRC=str(ROOT), OFA_NO_COMPANIONS="1", OFA_PROFILE="off")
            r = subprocess.run(["bash", str(ROOT / "quick-install.sh")], env=env, capture_output=True, text=True, timeout=300)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertFalse(Path(h, ".claude/settings.json").exists())
            self.assertTrue(Path(h, ".claude/agents").is_dir())


if __name__ == "__main__":
    unittest.main()
