"""Installing must never lose a user's settings or leave hooks that cannot run, and the guards must see real paths."""
import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fake_home import fake_env  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import guard_destructive  # noqa: E402
import install_hooks  # noqa: E402

NO_VERIFY = json.dumps({"tool_input": {"command": "git commit --no-verify -m x"}})


class SettingsTests(unittest.TestCase):
    def run_hooks(self, home, *args):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/install_hooks.py"), *args], env=fake_env(home), capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_user_settings_survive_install_reinstall_and_uninstall(self):
        name = "\u0928\u092e\u0938\u094d\u0924\u0947"
        mine = {"env": {"MY_KEY": "keep-me"}, "note": name, "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "echo mine"}]}]}}
        with tempfile.TemporaryDirectory() as home:
            settings = Path(home, ".claude/settings.json")
            settings.parent.mkdir()
            settings.write_text(json.dumps(mine, ensure_ascii=False), encoding="utf-8-sig")  # Notepad adds a BOM
            for _ in range(2):
                self.run_hooks(home)
                now = json.loads(settings.read_text(encoding="utf-8"))
                self.assertEqual((now["env"]["MY_KEY"], now["note"]), ("keep-me", name))
                self.assertEqual(now["env"]["OFA_SKILL_DIR"], str(ROOT))
                self.assertIn(mine["hooks"]["Stop"][0], now["hooks"]["Stop"])
            original = Path(home, "original.json")
            original.write_text(json.dumps(mine, ensure_ascii=False), encoding="utf-8-sig")
            self.run_hooks(home, "--uninstall")
            self.assertEqual(settings.read_bytes(), original.read_bytes())  # the user's own bytes, BOM included


    def test_marketplace_plugin_next_to_the_installer_is_named(self):
        with tempfile.TemporaryDirectory() as home:
            plugins = Path(home, ".claude/plugins/installed_plugins.json")
            plugins.parent.mkdir(parents=True)
            for key, warned in (("other@one-for-all", False), ("one-for-all@one-for-all", True)):
                plugins.write_text(json.dumps({"plugins": {key: []}}), encoding="utf-8")
                out = subprocess.run([sys.executable, str(ROOT / "scripts/install_hooks.py")], env=fake_env(home), capture_output=True, text=True).stdout
                self.assertEqual("claude plugin uninstall one-for-all@one-for-all" in out, warned, out)


class HookLaunchTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("sh"), "sh not available")
    def test_sh_launcher_finds_python_and_never_blocks_on_a_missing_file(self):
        with tempfile.TemporaryDirectory() as d:
            env = fake_env(d, OFA_PYTHON="/gone/python", OFA_PREFS_HOME=d)

            def run(*a):
                return subprocess.run(["sh", str(ROOT / "hooks/py.sh"), *a], input=NO_VERIFY, env=env, cwd=d, capture_output=True, text=True)
            self.assertEqual(run("no_such_script.py").returncode, 0)
            r = run("ofa_hooks.py", "no-verify")
            self.assertEqual(r.returncode, 2, r.stderr)
            self.assertIn("[OFA no-verify]", r.stderr)

    def test_windows_without_git_bash_gets_hooks_that_need_no_shell(self):
        block = json.loads((ROOT / "hooks/hooks.json").read_text(encoding="utf-8"))["hooks"]
        hooks = [h for groups in install_hooks._without_shell(block).values() for g in groups for h in g["hooks"]]
        total = sum(len(g["hooks"]) for groups in block.values() for g in groups)
        self.assertEqual(len(hooks), total)
        guard = next(h for h in hooks if h["args"][-1] == "no-verify")
        with tempfile.TemporaryDirectory() as d:
            def run(**extra):
                return subprocess.run([guard["command"], *guard["args"]], input=NO_VERIFY, env=fake_env(d, OFA_PREFS_HOME=d, **extra),
                                      cwd=d, capture_output=True, text=True)
            self.assertIn("[OFA no-verify]", run().stderr)
            self.assertEqual(run(OFA_DISABLED_HOOKS="no-verify").returncode, 0)

    def test_failed_pre_tool_hook_never_blocks(self):
        groups = json.loads((ROOT / "hooks/hooks.json").read_text(encoding="utf-8"))["hooks"]["PreToolUse"]
        self.assertEqual({h["onFailure"] for g in groups for h in g["hooks"]}, {"continue"})


class GuardTests(unittest.TestCase):
    def blocked(self, cmd):
        with mock.patch.object(sys, "argv", ["guard", cmd]), contextlib.redirect_stderr(io.StringIO()):
            return guard_destructive.main() == 2

    def test_home_and_drive_deletes_are_blocked(self):
        for cmd in ("rm -rf ~", "rm -rf ~/", "rm -rf ~/*", "rm -fr $HOME", 'rm -rf "$HOME"/', "rm -r -f ${HOME}/Documents", "rm -f -r /etc",
                    "rm --recursive --force /usr", "rm -rf build ~/", "rm -rf /c/Users/me", "cd x && rm -rf ~/; ls",
                    "Remove-Item -Recurse -Force $env:USERPROFILE", "Remove-Item C:\\ -Recurse -Force", 'Remove-Item -Path "C:\\Users\\A B" -Recurse',
                    "rd /s /q C:\\Windows", "ri -r -fo ~\\Documents"):
            self.assertTrue(self.blocked(cmd), cmd)

    def test_the_install_lines_an_ai_runs_pass_our_own_guard(self):
        # A machine that already has one-for-all updates through these, with the guard active.
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        note = next(ln for ln in readme.splitlines() if ln.startswith("> 1. **You can run shell commands**"))
        upgrade = subprocess.run([sys.executable, str(ROOT / "scripts/self_update.py"), "upgrade"], capture_output=True, text=True).stdout
        lines = [c for c in re.findall(r"`([^`]+)`", note) if "install." in c] + upgrade.splitlines()[:1]
        self.assertEqual(len(lines), 3, lines)
        for cmd in lines:
            self.assertFalse(self.blocked(cmd), cmd)

    def test_everyday_deletes_are_allowed(self):
        for cmd in ("rm -rf node_modules", "rm -rf ./dist build", "rm -rf /tmp/x", "rm -rf ~/code/app/node_modules", "rm -f ~/notes.txt",
                    "rm -rf build 2> /dev/null", "Remove-Item -Recurse .\\dist", "Remove-Item C:\\code\\app\\dist -Recurse -Force",
                    "Remove-Item ~/notes.txt -Force", "ls ~/ && rm -rf build", "git rm -r --cached src"):
            self.assertFalse(self.blocked(cmd), cmd)


class WindowsPathTests(unittest.TestCase):
    def hook(self, hid, **tool_input):
        with tempfile.TemporaryDirectory() as d:
            return subprocess.run([sys.executable, str(ROOT / "scripts/ofa_hooks.py"), hid], input=json.dumps({"tool_input": tool_input}),
                                  env=fake_env(d, OFA_PREFS_HOME=d), cwd=d, capture_output=True, text=True)

    def test_backslash_paths_follow_the_same_rules(self):
        self.assertIn("ask", self.hook("env-read", file_path="C:\\proj\\.env").stdout)
        self.assertEqual(self.hook("env-read", file_path="C:\\proj\\.env.example").stdout, "")
        key = "sk-ant-" + "a" * 30
        self.assertEqual(self.hook("secret-write", file_path="C:\\proj\\.env.local", content=key).returncode, 0)
        self.assertEqual(self.hook("secret-write", file_path="C:\\proj\\app.py", content=key).returncode, 2)


if __name__ == "__main__":
    unittest.main()
