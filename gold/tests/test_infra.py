"""Tests for the suite infrastructure: CLI, hooks, rules, instincts, routing eval, manifests.

Hub-only: these need no sibling field skills, so they run in the hub's own CI.
"""
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = os.path.join(ROOT, "scripts")


def run(*args):
    return subprocess.run([sys.executable, *args], capture_output=True, text=True, cwd=ROOT)


class Infra(unittest.TestCase):
    def test_ofa_selftest(self):
        r = run(os.path.join(S, "ofa.py"), "selftest")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_hooks_selftest(self):
        for h in ("secrets_block", "gate_guard", "cost_context_log", "session_save"):
            r = run(os.path.join(S, "hooks", h + ".py"), "--selftest")
            self.assertEqual(r.returncode, 0, f"{h}: {r.stdout}{r.stderr}")

    def test_secrets_block_blocks_rm_rf(self):
        r = subprocess.run([sys.executable, os.path.join(S, "hooks", "secrets_block.py")],
                           input='{"tool_name":"Bash","tool_input":{"command":"rm -rf /"}}',
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    def test_secrets_block_allows_safe(self):
        r = subprocess.run([sys.executable, os.path.join(S, "hooks", "secrets_block.py")],
                           input='{"tool_name":"Bash","tool_input":{"command":"npm test"}}',
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)

    def test_rules_pick_selftest(self):
        self.assertEqual(run(os.path.join(S, "rules_pick.py"), "--selftest").returncode, 0)

    def test_instincts_in_sync(self):
        self.assertEqual(run(os.path.join(S, "instincts.py"), "--check").returncode, 0)

    def test_routing_eval_passes(self):
        r = run(os.path.join(S, "route_eval.py"))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_manifests_valid(self):
        for n in ("skills.json", "profiles.json", "components.json"):
            json.load(open(os.path.join(ROOT, "manifests", n), encoding="utf-8"))
        prof = json.load(open(os.path.join(ROOT, "manifests", "profiles.json"), encoding="utf-8"))
        self.assertIn(prof["default"], prof["profiles"])

    def test_hooks_scripts_exist(self):
        hj = json.load(open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8"))
        import re
        for entries in hj["hooks"].values():
            for e in entries:
                for h in e.get("hooks", []):
                    m = re.search(r"hooks/([A-Za-z0-9_]+\.py)", h.get("command", ""))
                    if m:
                        self.assertTrue(os.path.isfile(os.path.join(S, "hooks", m.group(1))), m.group(1))

    def test_rules_registry_files_exist(self):
        reg = json.load(open(os.path.join(ROOT, "rules", "registry.json"), encoding="utf-8"))
        self.assertGreaterEqual(len(reg["languages"]), 20)
        for meta in reg["languages"].values():
            self.assertTrue(os.path.isfile(os.path.join(ROOT, meta["file"])), meta["file"])


if __name__ == "__main__":
    unittest.main(verbosity=2)


class Bench(unittest.TestCase):
    def test_quality_bench_selftest(self):
        self.assertEqual(run(os.path.join(S, "quality_bench.py"), "--selftest").returncode, 0)

    def test_llm_eval_builds(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "gold", "llm-eval", "run_llm_eval.py"), "--selftest"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
