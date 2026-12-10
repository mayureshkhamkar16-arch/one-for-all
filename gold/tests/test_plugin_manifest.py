#!/usr/bin/env python3
"""Claude Code refuses to load a plugin or marketplace whose manifest breaks its schema; /plugin install then fails."""
import json
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent.parent
PLUGIN = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
MARKET = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())


class PluginManifestTests(unittest.TestCase):
    def test_plugin_shape(self):
        self.assertIsInstance(PLUGIN["author"], dict)
        self.assertNotIn("userConfig", PLUGIN)
        for a in PLUGIN["agents"]:
            self.assertTrue(a.endswith(".md") and (ROOT / a).is_file(), a)

    def test_marketplace_shape(self):
        self.assertIsInstance(MARKET["owner"], dict)
        self.assertEqual(MARKET["plugins"][0]["name"], PLUGIN["name"])
        self.assertEqual(MARKET["plugins"][0]["version"], PLUGIN["version"])

    def test_hooks_json_has_only_hooks(self):
        self.assertEqual(list(json.loads((ROOT / "hooks" / "hooks.json").read_text())), ["hooks"])


if __name__ == "__main__":
    unittest.main()
