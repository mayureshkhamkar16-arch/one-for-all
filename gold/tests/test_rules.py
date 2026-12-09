"""Tests for the per-language rules pack. Hub-only."""
import importlib.util
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REG = json.load(open(os.path.join(ROOT, "rules", "registry.json"), encoding="utf-8"))


def load():
    spec = importlib.util.spec_from_file_location("rules_pick", os.path.join(ROOT, "scripts", "rules_pick.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


rp = load()


class Registry(unittest.TestCase):
    def test_at_least_20_languages(self):
        self.assertGreaterEqual(len(REG["languages"]), 20)

    def test_every_file_exists_and_nonempty(self):
        for lid, meta in REG["languages"].items():
            p = os.path.join(ROOT, meta["file"])
            self.assertTrue(os.path.isfile(p), meta["file"])
            self.assertGreater(len(open(p, encoding="utf-8").read().split()), 40, lid)

    def test_every_file_has_heading(self):
        for meta in REG["languages"].values():
            self.assertTrue(open(os.path.join(ROOT, meta["file"]), encoding="utf-8").read().startswith("# Rules:"))

    def test_triggers_lowercase(self):
        for lid, meta in REG["languages"].items():
            for t in meta["triggers"]:
                self.assertEqual(t, t.lower(), f"{lid}: {t}")

    def test_has_core_languages(self):
        for lid in ("php", "javascript", "typescript", "react", "python", "sql", "swift", "wordpress"):
            self.assertIn(lid, REG["languages"])


class Picker(unittest.TestCase):
    def test_php_by_extension(self):
        self.assertIn("rules/php.md", rp.pick("fix this", ["app.php"]))

    def test_react_by_trigger(self):
        self.assertIn("rules/react.md", rp.pick("add a react hook"))

    def test_sql_by_trigger(self):
        self.assertIn("rules/sql.md", rp.pick("optimize my postgres query"))

    def test_unknown_returns_empty(self):
        self.assertEqual(rp.pick("make me a sandwich"), [])

    def test_extension_outranks_nothing(self):
        got = rp.pick("write typescript", ["main.ts"])
        self.assertEqual(got[0], "rules/typescript.md")


if __name__ == "__main__":
    unittest.main(verbosity=2)
