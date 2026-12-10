#!/usr/bin/env python3
"""The output style must switch on at session start for plugin and settings.json installs alike."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent.parent
CLI = str(ROOT / "scripts" / "style_boot.py")


def run(cwd, *a, **env):
    return subprocess.run([sys.executable, "-I", CLI, *a], cwd=cwd, capture_output=True, text=True,
                          env={**os.environ, "OFA_STYLE": "", "OFA_NO_COMPANIONS": "1", **env})


class StyleBootTests(unittest.TestCase):
    def test_default_is_combo_with_rules(self):
        with tempfile.TemporaryDirectory() as d:
            out = run(d).stdout
            self.assertIn("Output style: combo", out)
            self.assertIn("smallest complete change", out)
            self.assertIn("Always on:", out)

    def test_project_choice_beats_env_and_off_is_silent(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, ".ofa").mkdir()
            Path(d, ".ofa/style").write_text("caveman\n")
            self.assertIn("Output style: caveman", run(d, OFA_STYLE="ponytail").stdout)
            Path(d, ".ofa/style").write_text("off\n")
            self.assertEqual(run(d).stdout, "")

    def test_hooks_work_without_installer_env(self):
        # plugin installs set CLAUDE_PLUGIN_ROOT, not OFA_SKILL_DIR; every hook must fall back between them
        hooks = json.loads((ROOT / "hooks" / "hooks.json").read_text())["hooks"]
        cmds = [h["command"] for v in hooks.values() for e in v for h in e["hooks"]]
        self.assertTrue(any("style_boot.py" in c for c in cmds))
        for c in cmds:
            self.assertNotIn('"$OFA_SKILL_DIR', c, c)


if __name__ == "__main__":
    unittest.main()
