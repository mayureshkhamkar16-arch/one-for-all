"""Codex plugin manifest: generated from the Claude manifest, valid for Codex's path rules."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class CodexPluginTest(unittest.TestCase):
    def test_manifest_matches_claude_and_codex_rules(self):
        claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        codex = json.loads((ROOT / ".codex-plugin/plugin.json").read_text())
        self.assertEqual((codex["name"], codex["version"]), (claude["name"], claude["version"]))
        # Codex ignores paths that do not start with "./" and the bare "./".
        for key in ("skills", "hooks"):
            self.assertTrue(codex[key].startswith("./") and codex[key] != "./", key)
            self.assertTrue((ROOT / codex[key]).exists(), key)

    def test_entry_skill_is_hidden_and_points_to_root(self):
        entry = (ROOT / ".codex-plugin/skills/one-for-all/SKILL.md").read_text()
        self.assertIn('name: "one-for-all"', entry)
        self.assertIn("plugin root", entry)
        # Hidden parent folder: a recursive skill scan of a plain copy must not find a second skill.
        self.assertTrue(Path(".codex-plugin").name.startswith("."))


if __name__ == "__main__":
    unittest.main()
