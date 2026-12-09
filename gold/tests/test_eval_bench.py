"""Tests for the added engineering tools: routing eval, instincts, quality bench, rules picker."""
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = os.path.join(ROOT, "scripts")


def run(*a):
    return subprocess.run([sys.executable, *a], capture_output=True, text=True, cwd=ROOT)


class Tools(unittest.TestCase):
    def test_routing_eval_passes(self):
        r = run(os.path.join(S, "route_eval.py"))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_instincts_in_sync(self):
        self.assertEqual(run(os.path.join(S, "instincts.py"), "--check").returncode, 0)

    def test_quality_bench_selftest(self):
        self.assertEqual(run(os.path.join(S, "quality_bench.py"), "--selftest").returncode, 0)

    def test_rules_pick_selftest(self):
        self.assertEqual(run(os.path.join(S, "rules_pick.py"), "--selftest").returncode, 0)

    def test_rules_registry_files_exist(self):
        import json
        reg = json.load(open(os.path.join(ROOT, "rules", "registry.json"), encoding="utf-8"))
        self.assertGreaterEqual(len(reg["languages"]), 20)
        for meta in reg["languages"].values():
            self.assertTrue(os.path.isfile(os.path.join(ROOT, meta["file"])), meta["file"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
