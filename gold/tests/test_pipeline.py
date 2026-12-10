"""Pipeline: start, gate refusal, advance, hackathon timeboxes."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = str(Path(__file__).resolve().parent.parent.parent / "scripts" / "pipeline.py")


def run(cwd, *a):
    return subprocess.run([sys.executable, "-I", CLI, *a], cwd=cwd, capture_output=True, text=True)


class PipelineTests(unittest.TestCase):
    def test_gates_block_then_advance(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("INTAKE", run(d, "start", "an app that splits bills").stdout)
            self.assertEqual(run(d, "done").returncode, 0)
            r = run(d, "done")
            self.assertEqual(r.returncode, 1)
            self.assertIn("brief.md", r.stdout)
            Path(d, ".ofa/brief.md").write_text("Goal: split bills among friends, UPI first, India.\n")
            self.assertIn("RESEARCH", run(d, "done").stdout)
            st = json.loads(run(d, "status", "--json").stdout)
            self.assertEqual([x["state"] for x in st["stages"][:3]], ["done", "done", "current"])

    def test_failed_gate_asks_and_waiver_is_recorded(self):
        with tempfile.TemporaryDirectory() as d:
            run(d, "start", "an app that splits bills")
            run(d, "done")
            r = run(d, "done")
            self.assertIn("DECISION NEEDED", r.stdout)
            self.assertIn("(recommended)", r.stdout)
            self.assertEqual(run(d, "waive").returncode, 2)  # a waiver needs the user's reason
            self.assertIn("RESEARCH", run(d, "waive", "user will write the brief later").stdout)
            st = json.loads(run(d, "status", "--json").stdout)
            self.assertEqual(st["waivers"][0]["stage"], "refine")
            self.assertEqual(st["stages"][2]["state"], "current")

    def test_hackathon_timeboxes(self):
        with tempfile.TemporaryDirectory() as d:
            out = run(d, "start", "AI study buddy", "--mode", "hackathon", "--hours", "48").stdout
            self.assertIn("Timebox ends", out)
            st = json.loads(run(d, "status", "--json").stdout)
            self.assertTrue(all(x["due"] for x in st["stages"]))

    def test_usage(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run(d, "start").returncode, 2)


if __name__ == "__main__":
    unittest.main()
