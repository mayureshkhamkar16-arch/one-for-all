#!/usr/bin/env python3
"""claude.ai keeps at most 200 files per skill and drops archives inside it; the build must fit and unpack exactly."""
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent.parent
CLI = str(ROOT / "scripts" / "build_claude_ai.py")


class BuildClaudeAiTests(unittest.TestCase):
    def test_zip_fits_and_unpacks_byte_for_byte(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d, "ofa.zip")
            r = subprocess.run([sys.executable, "-I", CLI, str(out)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            z = zipfile.ZipFile(out)
            names = z.namelist()
            self.assertLessEqual(len(names), 200)
            self.assertFalse([n for n in names if n.endswith(".zip")])
            self.assertTrue(z.read("one-for-all/SKILL.md").decode().startswith('---\nname: "one-for-all"'))
            z.extractall(d)
            dest = Path(d, "unpacked")
            r = subprocess.run([sys.executable, "-I", str(Path(d, "one-for-all", "unpack.py")), str(dest)],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            for f in ("SKILL.md", "scripts/route.py", "references/24-output-styles.md", ".claude-plugin/icon.png"):
                self.assertEqual((dest / f).read_bytes(), (ROOT / f).read_bytes(), f)


if __name__ == "__main__":
    unittest.main()
