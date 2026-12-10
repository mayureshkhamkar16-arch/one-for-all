"""Swarm finds planted bugs in a deliberately vulnerable local server, and refuses public targets."""
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.parse
from pathlib import Path

CLI = str(Path(__file__).resolve().parent.parent.parent / "scripts" / "swarm.py")


class Vuln(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        u = urllib.parse.urlsplit(self.path)
        q = urllib.parse.parse_qs(u.query)
        if u.path == "/.env":
            body, code = "DB_PASSWORD=hunter2\n", 200
        elif "q" in q:
            body, code = f"<html><body>You searched {q['q'][0]}</body></html>", 200
        else:
            body, code = '<html><body><img src="a.png"><form><input name="email"></form></body></html>', 200
        self.send_response(code)
        self.send_header("Content-Type", "text/html")
        self.send_header("Server", "Apache/2.4.1")
        self.end_headers()
        self.wfile.write(body.encode())


def cli(*args, cwd):
    return subprocess.run([sys.executable, "-I", CLI, *args], capture_output=True, text=True, cwd=cwd, timeout=120)


class SwarmTests(unittest.TestCase):
    def test_personas_200_mix(self):
        out = cli("personas", "--json", cwd=".").stdout
        ps = json.loads(out)
        self.assertEqual(len(ps), 200)
        self.assertGreaterEqual(len({p["type"] for p in ps}), 10)
        self.assertTrue(all("payload" in p for p in ps if p["type"] in ("bug-bounty", "pentester")))

    def test_finds_planted_bugs(self):
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Vuln)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            with tempfile.TemporaryDirectory() as d:
                r = cli("run", f"http://127.0.0.1:{srv.server_port}", "--users", "4", "--requests", "3", "--seed", "1", cwd=d)
                self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
                rep = json.load(open(os.path.join(d, ".ofa/swarm/report.json")))
                checks = {f["check"] for f in rep["findings"]}
                for want in ("exposed", "xss", "headers", "version-leak", "a11y", "rate"):
                    self.assertIn(want, checks)
                self.assertTrue(os.path.isfile(os.path.join(d, "reports/verify-test-swarm.json")))
                self.assertIn("load", rep["stats"])
        finally:
            srv.shutdown()

    def test_refuses_public_target(self):
        r = cli("run", "https://example.com", cwd=".")
        self.assertEqual(r.returncode, 2)
        self.assertIn("refused", r.stderr)


if __name__ == "__main__":
    unittest.main()
