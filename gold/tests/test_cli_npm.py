"""Tests for the npm/Node CLI shim. Skips when node is absent. Hub-only."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLI = os.path.join(ROOT, "bin", "cli.mjs")
NODE = shutil.which("node")


@unittest.skipUnless(NODE, "node not installed")
class Cli(unittest.TestCase):
    def node(self, *args):
        return subprocess.run([NODE, CLI, *args], capture_output=True, text=True, cwd=ROOT)

    def test_help(self):
        r = self.node("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("one-for-all", r.stdout)

    def test_plan_core(self):
        r = self.node("plan", "core")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("profile: core", r.stdout)

    def test_unknown_command_exit2(self):
        self.assertEqual(self.node("frobnicate").returncode, 2)

    def test_doctor(self):
        self.assertEqual(self.node("doctor").returncode, 0)


class PackageJson(unittest.TestCase):
    def test_bin_points_at_shim(self):
        pj = json.load(open(os.path.join(ROOT, "package.json"), encoding="utf-8"))
        self.assertEqual(pj["bin"]["one-for-all"], "bin/cli.mjs")
        self.assertTrue(os.path.isfile(CLI))

    def test_files_list_core_dirs(self):
        pj = json.load(open(os.path.join(ROOT, "package.json"), encoding="utf-8"))
        for d in ("scripts/", "manifests/", "hooks/", "rules/", "agents/"):
            self.assertIn(d, pj["files"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
