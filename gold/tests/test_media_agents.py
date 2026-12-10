"""Tests for media transcript parsing, source classification and agent export (stdlib unittest)."""
import importlib.util
import os
import subprocess
import sys
import tempfile
try:
    import tomllib  # Python 3.11+
except ModuleNotFoundError:  # 3.9 / 3.10
    tomllib = None
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T = load("scripts/media/transcribe.py", "transcribe")
E = load("scripts/export_agents.py", "export_agents")

VTT = """WEBVTT
Kind: captions

00:00:01.000 --> 00:00:03.000
Hello <c>world</c> &amp; friends

00:00:03.000 --> 00:00:05.000
Hello world &amp; friends
this is the second line

00:01:10.500 --> 00:01:12.000
New minute starts here
"""
SRT = "1\n00:00:00,500 --> 00:00:02,000\nFirst line\n\n2\n00:00:02,000 --> 00:00:04,000\nSecond line\n"


class MediaTests(unittest.TestCase):
    def test_vtt_dedupes_rolling_lines_and_cleans_markup(self):
        segs = T.parse_captions(VTT)
        self.assertEqual([t for _, t in segs], ["Hello world & friends", "this is the second line", "New minute starts here"])

    def test_srt(self):
        self.assertEqual([t for _, t in T.parse_captions(SRT)], ["First line", "Second line"])

    def test_timestamps_group_by_minute(self):
        out = T.format_transcript(T.parse_captions(VTT), True).splitlines()
        self.assertEqual(len(out), 2)
        self.assertTrue(out[0].startswith("[00:00:01]") and out[1].startswith("[00:01:10]"))

    def test_plain_has_no_stamps(self):
        self.assertNotIn("[", T.format_transcript(T.parse_captions(VTT), False))

    def test_classify(self):
        self.assertEqual(T.classify("https://example.com/v"), "url")
        with self.assertRaises(ValueError):
            T.classify("ftp://example.com/v")
        with self.assertRaises(ValueError):
            T.classify("/no/such/file.mp4")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.vtt"
            p.write_text(VTT)
            self.assertEqual(T.classify(str(p)), "captions")

    def test_cli_caption_file_end_to_end(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "talk.vtt"
            p.write_text(VTT)
            r = subprocess.run([sys.executable, "-I", str(ROOT / "scripts/media/transcribe.py"), str(p), "--out", str(Path(d) / "o")],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn('"method": "captions-file"', r.stdout)
            self.assertTrue(any(Path(d, "o").glob("*.transcript.txt")))


class ExportTests(unittest.TestCase):
    def test_export_produces_valid_toml_and_frontmatter(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(E.main(["--claude", f"{d}/c", "--codex", f"{d}/x"]), 0)
            tomls = sorted(Path(d, "x").glob("*.toml"))
            self.assertGreaterEqual(len(tomls), 10)
            for t in tomls:
                if tomllib is None:
                    continue
                data = tomllib.loads(t.read_text(encoding="utf-8"))
                self.assertEqual(data["name"], t.stem)
                self.assertTrue(data["description"] and data["developer_instructions"].strip())
            for m in Path(d, "c").glob("*.md"):
                self.assertTrue(m.read_text(encoding="utf-8").startswith(f"---\nname: {m.stem}\n"))
            self.assertFalse(Path(d, "c", "orchestrator.md").exists())
            self.assertEqual(E.main(["--check", "--claude", f"{d}/c", "--codex", f"{d}/x"]), 0)


if __name__ == "__main__":
    unittest.main()


class AsrAndInstallTests(unittest.TestCase):
    def test_asr_uses_faster_whisper_api_shape(self):
        import importlib.machinery
        import types
        fake = types.ModuleType("faster_whisper")
        fake.__spec__ = importlib.machinery.ModuleSpec("faster_whisper", None)
        seen = {}

        class Seg:
            def __init__(self, s, t):
                self.start, self.text = s, t

        class Model:
            def __init__(self, name, device="auto", compute_type="default"):
                seen["init"] = (name, device, compute_type)

            def transcribe(self, path, language=None, vad_filter=False):
                seen["tr"] = (path, language, vad_filter)
                return [Seg(0.0, " hello "), Seg(1.0, "")], types.SimpleNamespace(language="en")

        fake.WhisperModel = Model
        sys.modules["faster_whisper"] = fake
        try:
            with tempfile.TemporaryDirectory() as d:
                segs, method, lang = T.asr(Path("a.wav"), Path(d), "small", "auto")
        finally:
            del sys.modules["faster_whisper"]
        self.assertEqual(segs, [(0.0, "hello")])
        self.assertEqual((method, lang), ("faster-whisper", "en"))
        self.assertEqual(seen["init"], ("small", "auto", "default"))
        self.assertEqual(seen["tr"], ("a.wav", None, True))

    def test_real_faster_whisper_signature_if_installed(self):
        import inspect
        if importlib.util.find_spec("faster_whisper") is None:
            self.skipTest("faster-whisper not installed")
        from faster_whisper import WhisperModel
        self.assertTrue({"device", "compute_type"} <= set(inspect.signature(WhisperModel.__init__).parameters))
        self.assertTrue({"language", "vad_filter"} <= set(inspect.signature(WhisperModel.transcribe).parameters))

    def test_install_dry_run_project(self):
        I = load("scripts/install.py", "install")
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"OFA_NO_COMPANIONS": "1"}):
            self.assertEqual(I.main(["--project", d]), 0)
            self.assertTrue(any(Path(d, ".claude", "agents").glob("*.md")))
            self.assertTrue(any(Path(d, ".claude", "commands").glob("ofa-*.md")))
            self.assertIn("hooks", (Path(d, ".claude", "settings.json")).read_text())
            self.assertTrue(any(Path(d, ".codex", "agents").glob("*.toml")))
            self.assertEqual(I.main(["--project", d, "--dry-run"]), 0)
