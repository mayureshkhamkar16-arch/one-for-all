#!/usr/bin/env python3
"""Check which video and voice tools are installed and print install commands.

  media_doctor.py [--json] [--install]

--install runs only `python -m pip install --user -U yt-dlp faster-whisper` after you pass the flag.
ffmpeg is a system tool: the doctor prints the command for your OS but never runs it.
Package names and winget ids change; verify before relying on them.
"""
import importlib.util
import json
import platform
import shutil
import subprocess
import sys

TOOLS = [
    ("yt-dlp", "captions and audio from video URLs",
     lambda: bool(shutil.which("yt-dlp") or importlib.util.find_spec("yt_dlp"))),
    ("ffmpeg", "audio extraction and frames", lambda: bool(shutil.which("ffmpeg"))),
    ("ffprobe", "media duration for frames", lambda: bool(shutil.which("ffprobe"))),
    ("faster-whisper", "local speech to text (preferred)", lambda: bool(importlib.util.find_spec("faster_whisper"))),
    ("whisper-cli", "openai-whisper command line (fallback)", lambda: bool(shutil.which("whisper"))),
]

HINTS = {
    "Windows": {"ffmpeg": "winget install Gyan.FFmpeg", "yt-dlp": "python -m pip install -U yt-dlp"},
    "Darwin": {"ffmpeg": "brew install ffmpeg", "yt-dlp": "python3 -m pip install -U yt-dlp"},
    "Linux": {"ffmpeg": "sudo apt install ffmpeg (or your package manager)", "yt-dlp": "python3 -m pip install -U yt-dlp"},
}


def status():
    osname = platform.system()
    hints = HINTS.get(osname, HINTS["Linux"])
    rows = []
    for name, purpose, check in TOOLS:
        ok = check()
        if name in ("ffmpeg", "ffprobe"):
            how = hints["ffmpeg"]
        elif name == "yt-dlp":
            how = hints["yt-dlp"]
        elif name == "faster-whisper":
            how = "python -m pip install -U faster-whisper"
        else:
            how = "python -m pip install -U openai-whisper"
        rows.append({"tool": name, "ok": ok, "purpose": purpose, "install": how})
    return rows


def main(argv):
    rows = status()
    if "--install" in argv:
        cmd = [sys.executable, "-m", "pip", "install", "--user", "-U", "yt-dlp", "faster-whisper"]
        print("running:", " ".join(cmd))
        subprocess.run(cmd, check=False)
        rows = status()
    if "--json" in argv:
        print(json.dumps(rows, indent=2))
    else:
        for r in rows:
            print(f"{'ok     ' if r['ok'] else 'MISSING'} {r['tool']:15} {r['purpose']}" + ("" if r["ok"] else f"  ->  {r['install']}"))
    return 0 if all(r["ok"] for r in rows if r["tool"] in ("yt-dlp", "ffmpeg", "faster-whisper")) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
