#!/usr/bin/env python3
"""claude.ai rejects a skill zip with more than 200 files; the build must stay under it and keep the whole skill."""
import io
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
CLI = str(Path(__file__).resolve().parent.parent.parent / "scripts" / "build_claude_ai.py")


class BuildClaudeAiTests(unittest.TestCase):
    def test_zip_fits_and_bundle_holds_the_skill(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d, "ofa.zip")
            r = subprocess.run([sys.executable, "-I", CLI, str(out)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            z = zipfile.ZipFile(out)
            self.assertLessEqual(len(z.namelist()), 200)
            skill = z.read("one-for-all/SKILL.md").decode()
            self.assertTrue(skill.startswith('---\nname: "one-for-all"'))
            self.assertIn("ofa-bundle.zip", skill)
            inner = zipfile.ZipFile(io.BytesIO(z.read("one-for-all/ofa-bundle.zip"))).namelist()
            for must in ("SKILL.md", "scripts/route.py", "references/24-output-styles.md", "agents/design-master.md"):
                self.assertIn(must, inner)


if __name__ == "__main__":
    unittest.main()
