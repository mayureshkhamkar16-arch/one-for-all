"""Self-update flags references whose last commit is past their class limit (offline)."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = str(Path(__file__).resolve().parent.parent.parent / "scripts" / "self_update.py")


class SelfUpdateTests(unittest.TestCase):
    def test_stale_security_reference(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "references").mkdir()
            Path(d, "references/security-headers.md").write_text("# headers\n")
            Path(d, "references/history.md").write_text("# history\n")
            env = {**os.environ, "GIT_AUTHOR_DATE": "2025-01-01T00:00:00", "GIT_COMMITTER_DATE": "2025-01-01T00:00:00",
                   "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}
            for c in (["init", "-q"], ["add", "."], ["commit", "-qm", "old"]):
                subprocess.run(["git", "-C", d, *c], env=env, check=True)
            r = subprocess.run([sys.executable, "-I", CLI, "check", "--root", d, "--offline"], cwd=d, capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stderr)
            self.assertIn("security-headers.md", r.stdout)
            self.assertIn("limit 30", r.stdout)
            self.assertTrue(Path(d, ".ofa/self-update.md").is_file())


if __name__ == "__main__":
    unittest.main()
