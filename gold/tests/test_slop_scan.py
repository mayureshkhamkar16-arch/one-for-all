"""Slop scanner catches planted design and code slop and stays quiet on clean files."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = str(Path(__file__).resolve().parent.parent.parent / "scripts" / "slop_scan.py")


def run(*a):
    return subprocess.run([sys.executable, "-I", CLI, *a], capture_output=True, text=True)


SLOPPY_TSX = """export function Hero() {
  return <section className="bg-gradient-to-r from-purple-500 to-pink-500 text-center">
    <h1 className="bg-clip-text text-transparent">Unlock the power of AI</h1>
    <p>Lorem ipsum dolor sit amet</p>
    <button className="transition-all outline-none">Start</button>
  </section>
}
"""
SLOPPY_PY = """API_KEY = "sk_live_abcdefghijklmnop"
def get(x):
    return fetch(x)
try:
    go()
except Exception:
    pass
"""
CLEAN_TSX = """export function Hero() {
  return <section className="mx-auto max-w-5xl px-6">
    <h1 className="font-display text-5xl">Invoices paid in 2 days, not 30</h1>
    <button className="transition-transform duration-150 focus-visible:ring-2">Start free</button>
  </section>
}
"""


class SlopTests(unittest.TestCase):
    def test_catches_planted_slop(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "hero.tsx").write_text(SLOPPY_TSX)
            Path(d, "api.py").write_text(SLOPPY_PY)
            r = run(d, "--json")
            rules = {f["rule"] for f in json.loads(r.stdout)}
            for want in ("SL-D01", "SL-D03", "SL-D08", "SL-D12", "SL-D16", "SL-C04", "SL-C08", "SL-C11"):
                self.assertIn(want, rules)
            self.assertEqual(run(d).returncode, 1)

    def test_clean_file_passes(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "hero.tsx").write_text(CLEAN_TSX)
            r = run(d, "--fail-on", "warn")
            self.assertEqual(r.returncode, 0, r.stdout)

    def test_duplicate_block_flagged(self):
        block = "".join(f"    total_{i} = compute_value(item, factor_{i}, offset)\n" for i in range(7))
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.py").write_text("def a(item, offset):\n" + block)
            Path(d, "b.py").write_text("def b(item, offset):\n" + block)
            rules = {f["rule"] for f in json.loads(run(d, "--json").stdout)}
            self.assertIn("SL-C14", rules)

    def test_usage(self):
        self.assertEqual(run().returncode, 2)


if __name__ == "__main__":
    unittest.main()
