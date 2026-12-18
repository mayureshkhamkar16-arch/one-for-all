#!/usr/bin/env python3
"""One adapter table drives every tool: selftest, conformance per adapter, and a seeded slice of the self swarm."""
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import adapters  # noqa: E402


class AdapterTests(unittest.TestCase):
    def test_selftest_install_uninstall_restores_home(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/adapters.py"), "--selftest"], capture_output=True,
                           text=True, timeout=300, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_every_adapter_conforms(self):
        ref = (ROOT / "references/69-tool-adapters.md").read_text(encoding="utf-8")
        self.assertEqual(len(adapters.IDS), len(set(adapters.IDS)))
        for a in adapters.ADAPTERS:
            with self.subTest(a["id"]):
                self.assertIn(f"`{a['id']}`", ref)
                self.assertIn(a["tier"], {"A", "B", "C", "?"})
                self.assertIn(a["status"], {"VERIFIED", "PARTIAL", "KEPT", "UNVERIFIED"})
                writes = a.get("skills") or a.get("commands") or a.get("agents")
                self.assertTrue(writes or a.get("manual"))
                if a["status"] == "UNVERIFIED":
                    self.assertFalse(writes, "no automatic writes to unverified paths")
                for rel in [a.get("skills")] + [x[0] for x in (a.get("commands"), a.get("agents")) if x]:
                    if rel:
                        self.assertFalse(rel.startswith("/") or ".." in rel, rel)
                if a.get("commands"):
                    self.assertIn(a["commands"][1], {"md", "toml"})

    def test_toml_commands_parse(self):
        try:
            import tomllib
        except ImportError:
            self.skipTest("tomllib needs Python 3.11")
        for f in sorted((ROOT / "commands").glob("ofa-*.md")):
            doc = tomllib.loads(adapters.to_toml(f.read_text(encoding="utf-8"), "/skill"))
            self.assertTrue(doc["prompt"], f.name)
            self.assertNotIn("$ARGUMENTS", doc["prompt"])

    def test_refuses_a_source_that_is_not_the_skill(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/adapters.py"), "install", "--src", "/", "--dry-run"],
                           capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 2)
        self.assertIn("not a one-for-all skill folder", r.stderr)

    def test_self_swarm_slice_is_green(self):
        for group in ("contract", "hostile", "ai-tool"):
            r = subprocess.run([sys.executable, str(ROOT / "scripts/self_swarm.py"), "--seed", "7", "--group", group],
                               capture_output=True, text=True, timeout=900)
            self.assertEqual(r.returncode, 0, r.stdout[-2000:])
            self.assertRegex(r.stdout, r"seed 7")


if __name__ == "__main__":
    unittest.main()
