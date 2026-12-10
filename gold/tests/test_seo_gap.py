"""SEO gap finds terms, schema and seed-keyword gaps from local pages."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = str(Path(__file__).resolve().parent.parent.parent / "scripts" / "seo_gap.py")
COMP = ('<html><head><title>Bill splitting app with UPI</title><script type="application/ld+json">{"@type":"FAQPage"}</script></head>'
        "<body><h1>Bill splitting app</h1><h2>Settle up over UPI</h2><p>Settle up over UPI. Group expenses on trips, group expenses again.</p></body></html>")


class SeoGapTests(unittest.TestCase):
    def test_gap(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "mine.html").write_text("<html><head><title>Split bills</title></head><body><h1>Split bills</h1><p>Split bills fast.</p></body></html>")
            Path(d, "a.html").write_text(COMP)
            Path(d, "b.html").write_text(COMP)
            r = subprocess.run([sys.executable, "-I", CLI, f"{d}/mine.html", f"{d}/a.html", f"{d}/b.html", "--keyword", "split bills", "--json"],
                               capture_output=True, text=True)
            rep = json.loads(r.stdout)
            self.assertIn("upi", [m["term"] for m in rep["missing_terms"]])
            self.assertEqual(rep["schema_gaps"], ["FAQPage"])
            self.assertTrue(rep["seed"]["title"] and not rep["seed"]["description"])
            self.assertIn("Settle up over UPI", rep["heading_gaps"])


if __name__ == "__main__":
    unittest.main()
