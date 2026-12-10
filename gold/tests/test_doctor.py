#!/usr/bin/env python3
"""The health check a new user runs first must pass on a clean checkout."""
import os
import subprocess
import sys
import unittest

sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class DoctorTests(unittest.TestCase):
    def test_clean_checkout_is_healthy(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "doctor.py")],
                           capture_output=True, text=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
