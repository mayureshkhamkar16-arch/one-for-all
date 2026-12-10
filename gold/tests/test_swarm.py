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
        if u.path == "/app.js":
            body, code = "console.log(1)\n", 200
        elif u.path == "/s.css":
            body, code = ".hero{width:100vw}\n", 200
        elif u.path == "/.env":
            body, code = "DB_PASSWORD=hunter2\n", 200
        elif "q" in q:
            body, code = f"<html><body>You searched {q['q'][0]}</body></html>", 200
        else:
            body, code = '<html><head><link rel="stylesheet" href="/s.css"><script src="/app.js"></script></head><body><img src="a.png"><form><input name="email"></form></body></html>', 200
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
                for want in ("exposed", "xss", "headers", "version-leak", "a11y", "rate", "responsive"):
                    self.assertIn(want, checks)
                self.assertTrue(os.path.isfile(os.path.join(d, "reports/verify-test-swarm.json")))
                self.assertIn("load", rep["stats"])
                self.assertEqual(len(rep["devices"]), 14)
                titles = " | ".join(f["title"] for f in rep["findings"] if f["check"] == "perf")
                self.assertIn("render-blocking script", titles)
                self.assertIn("Static assets are not cached", titles)
                self.assertIn("without width and height", titles)
        finally:
            srv.shutdown()

    def test_personas_cover_every_screen(self):
        sys.path.insert(0, str(Path(CLI).parent))
        import swarm
        import viewport_audit
        self.assertEqual(swarm.WIDTHS, viewport_audit.WIDTHS)
        ps = swarm.personas()
        self.assertEqual({p["width"] for p in ps}, set(swarm.WIDTHS))
        self.assertTrue(all(p["width"] <= 414 for p in ps if p["type"] == "mobile"))
        self.assertEqual(swarm.device(280), "mobile-280")
        self.assertEqual(swarm.device(5120), "ultrawide-5120")

    def test_viewport_sweep_maps_to_personas(self):
        sys.path.insert(0, str(Path(CLI).parent))
        import swarm
        from unittest import mock
        fake = json.dumps({"errors": 1, "results": [
            {"width": 280, "issues": [{"severity": "error", "message": "horizontal overflow (600px > 280px)"}]},
            {"width": 1920, "issues": [{"severity": "warn", "message": "content spans 1904px"}]},
            {"width": 1440, "issues": []}]})
        sw = swarm.Swarm("http://127.0.0.1:1")
        with tempfile.TemporaryDirectory() as d, mock.patch.object(swarm.subprocess, "run", return_value=subprocess.CompletedProcess([], 1, fake, "")):
            res = sw.viewports(d, {280: ["P001"], 1920: ["P009"], 1440: ["P008"]})
        self.assertEqual(res["exit"], 1)
        self.assertEqual([(f["severity"], f["personas"]) for f in sw.findings], [("S2", ["P001"]), ("S3", ["P009"])])
        with mock.patch.object(swarm.subprocess, "run", return_value=subprocess.CompletedProcess([], 3, "", "error: pip install playwright")):
            self.assertIn("playwright", swarm.Swarm("http://127.0.0.1:1").viewports(".", {280: []})["error"])

    def test_refuses_public_target(self):
        r = cli("run", "https://example.com", cwd=".")
        self.assertEqual(r.returncode, 2)
        self.assertIn("refused", r.stderr)


if __name__ == "__main__":
    unittest.main()
