"""Agent team channel: concurrency-safe ids, ask/answer, gate on open blockers."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BUS = ROOT / "scripts" / "agent_bus.py"


class AgentBusTest(unittest.TestCase):
    def run_bus(self, work, *args):
        env = dict(os.environ, OFA_WORK_DIR=str(work))
        return subprocess.run([sys.executable, str(BUS), *args], capture_output=True, text=True, env=env, timeout=120)

    def test_selftest(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_bus(d, "--selftest")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_blocker_gates_until_resolved(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(self.run_bus(d, "summary").stdout, "")
            self.run_bus(d, "post", "--from", "security-master", "--to", "all", "--kind", "blocker", "token in client bundle")
            self.assertEqual(self.run_bus(d, "board", "--gate").returncode, 1)
            self.assertIn("blocker", self.run_bus(d, "summary").stdout)
            self.run_bus(d, "resolve", "--from", "security-master", "1", "moved to server")
            self.assertEqual(self.run_bus(d, "board", "--gate").returncode, 0)


if __name__ == "__main__":
    unittest.main()
