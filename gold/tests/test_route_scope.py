"""Router scope: whole products run the pipeline, single tasks load only their own files."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def plan(text):
    r = subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "route.py"), text, "--json"], capture_output=True, text=True)
    return json.loads(r.stdout)


class ScopeTests(unittest.TestCase):
    def test_whole_products_are_pipeline(self):
        for t in ("mujhe ek food delivery mobile app banana hai", "build a complete saas for invoices", "hackathon 48h study app"):
            self.assertEqual(plan(t)["scope"], "PIPELINE", t)

    def test_single_tasks_are_piece_and_light(self):
        p = plan("seo audit traffic drop sitemap")
        self.assertEqual(p["scope"], "PIECE")
        self.assertIn("references/domains/seo-master.md", p["load"])
        self.assertNotIn("references/domains/security.md", p["load"])  # always-on guard loads its checklist only
        self.assertTrue(all((ROOT / f).is_file() for f in p["load"]))


if __name__ == "__main__":
    unittest.main()
