"""The agent setup scanner finds poisoned instructions, open permissions, risky hooks, loose MCP servers and secrets."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CLI = str(ROOT / "scripts" / "agent_scan.py")


class AgentScanTests(unittest.TestCase):
    def test_selftest(self):
        r = subprocess.run([sys.executable, "-I", CLI, "--selftest"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_this_repository_is_clean(self):
        # OFA ships agents, commands, hooks and SKILL.md; none may trip its own scanner.
        r = subprocess.run([sys.executable, "-I", CLI, "--path", str(ROOT)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("no findings", r.stdout)


if __name__ == "__main__":
    unittest.main()
