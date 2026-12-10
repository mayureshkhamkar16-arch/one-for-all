"""Tests for the token economy CLI (stdlib unittest)."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = str(Path(__file__).resolve().parent.parent.parent / "scripts" / "token_saver.py")


TMP = tempfile.mkdtemp()  # keeps .ofa/raw out of the repo


def run(stdin, *args):
    return subprocess.run([sys.executable, "-I", CLI, *args], input=stdin, capture_output=True, text=True, cwd=TMP)


class TokenSaverTests(unittest.TestCase):
    def test_errors_survive_and_repeats_fold(self):
        log = "".join(f"retry {i} ok\n" for i in range(1, 40)) + "ERROR: db refused\n" + "same\n" * 5
        r = run(log, "squeeze", "-")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("ERROR: db refused", r.stdout)
        self.assertIn("similar lines", r.stdout)
        self.assertIn("(x5)", r.stdout)
        self.assertLess(len(r.stdout), len(log))

    def test_never_worse_and_nothing_hidden(self):
        self.assertEqual(run("short\n", "squeeze", "-").stdout, "short\n")
        log = "".join(f"step {i} ok\n" for i in range(50))
        out = run(log, "squeeze", "-").stdout
        path = out.strip().splitlines()[-1].split("full output: ")[1].rstrip("]")
        self.assertEqual(open(os.path.join(TMP, path)).read(), log)

    def test_json_arrays_trimmed(self):
        out = json.loads(run(json.dumps(list(range(100))), "squeeze", "-", "--json-items", "3", "--no-raw").stdout)
        self.assertEqual(out[:3], [0, 1, 2])
        self.assertEqual(out[3], {"_omitted_items": 97})

    def test_plan_keeps_deliverables_full(self):
        rows = json.loads(run("", "plan", "--json").stdout)
        self.assertTrue(any("legal" in str(r).lower() and "full" in str(r).lower() for r in rows))


if __name__ == "__main__":
    unittest.main()
