"""Tests for scripts/ofa.py (install CLI). Hub-only."""
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OFA = os.path.join(ROOT, "scripts", "ofa.py")


def run(*args):
    return subprocess.run([sys.executable, OFA, *args], capture_output=True, text=True, cwd=ROOT)


class Ofa(unittest.TestCase):
    def test_help(self):
        self.assertEqual(run("--help").returncode, 0)

    def test_plan_each_profile(self):
        for p in ("minimal", "core", "full"):
            r = run("plan", p)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn(f"profile: {p}", r.stdout)

    def test_plan_unknown_profile_errors(self):
        self.assertNotEqual(run("plan", "nope").returncode, 0)

    def test_full_superset_of_core_superset_of_minimal(self):
        prof = json.load(open(os.path.join(ROOT, "manifests", "profiles.json"), encoding="utf-8"))["profiles"]
        mn, co, fl = (set(prof[k]["skills"]) for k in ("minimal", "core", "full"))
        self.assertTrue(mn <= co <= fl)

    def test_doctor(self):
        self.assertEqual(run("doctor").returncode, 0, run("doctor").stdout)

    def test_audit(self):
        self.assertEqual(run("audit").returncode, 0, run("audit").stdout)

    def test_repair(self):
        self.assertEqual(run("repair").returncode, 0)

    def test_selftest(self):
        self.assertEqual(run("selftest").returncode, 0)

    def test_unknown_command_errors(self):
        self.assertNotEqual(run("frobnicate").returncode, 0)

    def test_apply_dry_run_touches_nothing(self):
        receipt = os.path.join(ROOT, "manifests", ".installed.json")
        before = os.path.exists(receipt)
        self.assertEqual(run("apply", "core", "--dry-run").returncode, 0)
        self.assertEqual(os.path.exists(receipt), before)

    def test_doctor_hub_only(self):
        # missing field skills must not fail doctor
        self.assertEqual(run("doctor", "--skills-dir", "/nonexistent-dir-xyz").returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
