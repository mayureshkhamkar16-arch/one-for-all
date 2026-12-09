"""Deeper hook behaviour tests. Hub-only."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HK = os.path.join(ROOT, "scripts", "hooks")


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HK, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


sb = load("secrets_block")
gg = load("gate_guard")
cc = load("cost_context_log")
ss = load("session_save")


class Secrets(unittest.TestCase):
    def ev(self, name, ti):
        return bool(sb.evaluate({"tool_name": name, "tool_input": ti}))

    def test_aws_key(self):
        self.assertTrue(self.ev("Write", {"file_path": "a.py", "content": "k=AKIAIOSFODNN7EXAMPLE"}))

    def test_private_key(self):
        self.assertTrue(self.ev("Write", {"file_path": "k.pem", "content": "-----BEGIN RSA PRIVATE KEY-----"}))

    def test_stripe_live(self):
        self.assertTrue(self.ev("Write", {"file_path": "a.js", "content": "const k='sk_live_abcdef0123456789'"}))

    def test_github_token(self):
        self.assertTrue(self.ev("Edit", {"file_path": "a", "new_string": "ghp_" + "a" * 36}))

    def test_env_values(self):
        self.assertTrue(self.ev("Write", {"file_path": ".env", "content": "API_KEY=zzzzzzzz"}))

    def test_safe_code(self):
        self.assertFalse(self.ev("Write", {"file_path": "a.ts", "content": "export const x = 1"}))

    def test_fork_bomb(self):
        self.assertTrue(self.ev("Bash", {"command": ":(){ :|:& };:"}))

    def test_force_push_plain_blocked(self):
        self.assertTrue(self.ev("Bash", {"command": "git push origin main --force"}))

    def test_force_with_lease_ok(self):
        self.assertFalse(self.ev("Bash", {"command": "git push --force-with-lease"}))

    def test_non_mutating_tool_ignored(self):
        self.assertFalse(self.ev("Read", {"file_path": "secrets.env"}))


class Gate(unittest.TestCase):
    def test_deploy_without_ledger_blocks(self):
        self.assertIsNotNone(gg.evaluate({"tool_name": "Bash", "tool_input": {"command": "vercel --prod"}, "cwd": "/nope"}))

    def test_npm_publish_blocks_without_ledger(self):
        self.assertIsNotNone(gg.evaluate({"tool_name": "Bash", "tool_input": {"command": "npm publish"}, "cwd": "/nope"}))

    def test_non_deploy_allowed(self):
        self.assertIsNone(gg.evaluate({"tool_name": "Bash", "tool_input": {"command": "npm run build"}}))

    def test_green_ledger_allows(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, ".ofa"))
            json.dump({g: "pass" for g in gg.SHIP_GATES}, open(os.path.join(d, ".ofa", "gates.json"), "w"))
            self.assertIsNone(gg.evaluate({"tool_name": "Bash", "tool_input": {"command": "vercel --prod"}, "cwd": d}))

    def test_red_ledger_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, ".ofa"))
            json.dump({"G5": "fail"}, open(os.path.join(d, ".ofa", "gates.json"), "w"))
            self.assertIsNotNone(gg.evaluate({"tool_name": "Bash", "tool_input": {"command": "firebase deploy"}, "cwd": d}))


class Telemetry(unittest.TestCase):
    def test_record_shape(self):
        r = cc.record({"session_id": "s", "tool_name": "Write", "tool_input": {"file_path": "a"}, "tool_response": {}})
        self.assertEqual(r["tool"], "Write")
        self.assertIn("ts", r)

    def test_session_render(self):
        out = ss.render("sid", {"turns": {"user": 2, "assistant": 3}, "tools": {"Bash": 4}, "last_user": "hi"})
        self.assertIn("sid", out)
        self.assertIn("Bash", out)

    def test_hook_fail_open_on_garbage(self):
        for name in ("secrets_block", "gate_guard", "cost_context_log", "session_save"):
            r = subprocess.run([sys.executable, os.path.join(HK, name + ".py")],
                               input="not json", capture_output=True, text=True)
            self.assertIn(r.returncode, (0, 2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
