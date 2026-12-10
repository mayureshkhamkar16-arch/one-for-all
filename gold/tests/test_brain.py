"""Project brain: code graph, notes with wikilinks, preferences, recall."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = str(Path(__file__).resolve().parent.parent.parent / "scripts" / "brain.py")


def run(cwd, *a):
    return subprocess.run([sys.executable, "-I", CLI, *a], cwd=cwd, capture_output=True, text=True)


class BrainTests(unittest.TestCase):
    def test_graph_notes_prefs_ask(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "src").mkdir()
            Path(d, "src/util.ts").write_text("export const x = 1\n")
            Path(d, "src/app.ts").write_text("import { x } from './util'\n")
            Path(d, "src/pkg").mkdir()
            Path(d, "src/pkg/__init__.py").write_text("")
            Path(d, "src/pkg/a.py").write_text("from .b import y\n")
            Path(d, "src/pkg/b.py").write_text("y = 2\n")
            out = json.loads(run(d, "sync").stdout)
            self.assertEqual(out["edges"], 2)
            g = json.loads(Path(d, ".ofa/brain/graph.json").read_text())
            self.assertIn({"from": "src/app.ts", "to": "src/util.ts"}, g["edges"])
            self.assertIn({"from": "src/pkg/a.py", "to": "src/pkg/b.py"}, g["edges"])
            run(d, "note", "Auth decision", "--body", "We chose passkeys over SMS OTP", "--links", "Security baseline")
            self.assertIn("[[notes/security-baseline|Security baseline]]", Path(d, ".ofa/brain/notes/auth-decision.md").read_text())
            run(d, "prefer", "font", "Satoshi + Fraunces")
            self.assertIn("font: Satoshi + Fraunces", Path(d, ".ofa/brain/user-model.md").read_text())
            self.assertIn("auth-decision", run(d, "ask", "passkeys").stdout)
            self.assertIn("[[notes/auth-decision]]", run(d, "index").stdout)


if __name__ == "__main__":
    unittest.main()
