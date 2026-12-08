#!/usr/bin/env python3
"""Turn a video URL, video file, audio file or caption file into a text transcript.

  transcribe.py SOURCE [--out DIR] [--lang auto] [--caption-langs "en.*"] [--model small]
                [--timestamps] [--allow-audio-download] [--frames N | --frames-only]

Order of attack (cheapest first):
  1. Captions or subtitles: from a URL via yt-dlp, or a local .vtt/.srt file.
  2. Speech to text on a local audio or video file: faster-whisper, then the openai-whisper CLI.
  3. URL without captions: only with --allow-audio-download, fetch audio via yt-dlp, then step 2.

No model can watch video. This tool gives text (and optional still frames) that a model can read.
Use it only on content you may process. Respect the source platform's terms.
Stdlib only; yt-dlp, ffmpeg and faster-whisper are optional (see media_doctor.py).
"""
import argparse
import html
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from collections import deque
from pathlib import Path
from urllib.parse import urlparse

CUE = re.compile(r"((?:\d{1,2}:)?\d{1,2}:\d{2}[.,]\d{1,3})\s*-->\s*((?:\d{1,2}:)?\d{1,2}:\d{2}[.,]\d{1,3})")
TAG = re.compile(r"<[^>]+>")
CAPTION_EXT = {".vtt", ".srt"}
MAX_FRAMES = 24


def to_seconds(stamp):
    """Convert 'hh:mm:ss.mmm' or 'mm:ss,mmm' to float seconds."""
    parts = stamp.replace(",", ".").split(":")
    secs = 0.0
    for p in parts:
        secs = secs * 60 + float(p)
    return secs


def parse_captions(text):
    """Return [(start_seconds, line)] from WebVTT or SRT text, removing rolling-caption repeats."""
    out, recent = [], deque(maxlen=6)
    start, in_cue = 0.0, False
    for raw in text.splitlines():
        line = raw.strip()
        m = CUE.search(line)
        if m:
            start, in_cue = to_seconds(m.group(1)), True
            continue
        if not line:
            in_cue = False
            continue
        if not in_cue:
            continue
        line = html.unescape(TAG.sub("", line)).strip()
        if line and line not in recent:
            recent.append(line)
            out.append((start, line))
    return out


def format_transcript(segments, timestamps):
    """Join segments into text. With timestamps, start a new paragraph about every 60 seconds."""
    if not timestamps:
        return " ".join(t for _, t in segments).strip() + "\n"
    paras, bucket, current = [], -1, []
    for start, line in segments:
        b = int(start // 60)
        if b != bucket and current:
            paras.append(current)
            current = []
        if not current:
            current = [start]
        bucket = b
        current.append(line)
    if current:
        paras.append(current)
    lines = []
    for p in paras:
        s = int(p[0])
        lines.append(f"[{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}] " + " ".join(p[1:]))
    return "\n".join(lines) + "\n"


def classify(source):
    """Return 'url', 'captions' or 'media'; raise ValueError for an unusable source."""
    parsed = urlparse(source)
    if parsed.scheme in ("http", "https") and parsed.netloc:
        return "url"
    if parsed.scheme and len(parsed.scheme) > 1:
        raise ValueError("only http and https URLs or local paths are accepted")
    path = Path(source)
    if not path.is_file():
        raise ValueError(f"file not found: {source}")
    return "captions" if path.suffix.lower() in CAPTION_EXT else "media"


def run(cmd):
    """Run a command without a shell; return CompletedProcess (never raises on non-zero exit)."""
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def ytdlp_cmd():
    exe = shutil.which("yt-dlp")
    if exe:
        return [exe]
    if importlib.util.find_spec("yt_dlp"):
        return [sys.executable, "-m", "yt_dlp"]
    return None


def fetch_captions(url, outdir, langs):
    base = ytdlp_cmd()
    if not base:
        raise RuntimeError("yt-dlp not found; run media_doctor.py --install")
    cmd = base + ["--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs", langs,
                  "--sub-format", "vtt/srt/best", "--convert-subs", "vtt", "--no-playlist",
                  "-o", str(outdir / "%(id)s.%(ext)s"), "--", url]
    run(cmd)
    found = sorted(outdir.glob("*.vtt"))
    return found[0] if found else None


def fetch_audio(url, outdir):
    base = ytdlp_cmd()
    if not base or not shutil.which("ffmpeg"):
        raise RuntimeError("yt-dlp and ffmpeg are required for audio download")
    cmd = base + ["-x", "--audio-format", "wav", "--no-playlist",
                  "-o", str(outdir / "%(id)s.%(ext)s"), "--", url]
    run(cmd)
    found = sorted(outdir.glob("*.wav"))
    return found[0] if found else None


def to_wav(src, outdir):
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg not found; run media_doctor.py --install")
    wav = outdir / (Path(src).stem + ".16k.wav")
    r = run(["ffmpeg", "-y", "-i", str(Path(src).resolve()), "-vn", "-ac", "1", "-ar", "16000", "-f", "wav", str(wav)])
    if r.returncode != 0 or not wav.is_file():
        raise RuntimeError("ffmpeg could not extract audio")
    return wav


def asr(wav, outdir, model, lang):
    """Speech to text. Returns (segments, method, language)."""
    if importlib.util.find_spec("faster_whisper"):
        from faster_whisper import WhisperModel
        m = WhisperModel(model, device="auto", compute_type="default")
        segs, info = m.transcribe(str(wav), language=None if lang == "auto" else lang, vad_filter=True)
        return [(s.start, s.text.strip()) for s in segs if s.text.strip()], "faster-whisper", info.language
    exe = shutil.which("whisper")
    if exe:
        cmd = [exe, str(wav), "--model", model, "--output_format", "vtt", "--output_dir", str(outdir)]
        if lang != "auto":
            cmd += ["--language", lang]
        run(cmd)
        vtt = outdir / (wav.stem + ".vtt")
        if vtt.is_file():
            return parse_captions(vtt.read_text(encoding="utf-8", errors="replace")), "openai-whisper-cli", lang
    raise RuntimeError("no speech-to-text engine found; run media_doctor.py --install")


def extract_frames(src, outdir, count):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RuntimeError("ffmpeg and ffprobe are required for frames")
    count = max(1, min(count, MAX_FRAMES))
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(Path(src).resolve())])
    try:
        dur = float(r.stdout.strip())
    except ValueError:
        raise RuntimeError("could not read media duration")
    fdir = outdir / "frames"
    fdir.mkdir(parents=True, exist_ok=True)
    files = []
    for i in range(count):
        target = fdir / f"frame_{i:02d}.jpg"
        run(["ffmpeg", "-y", "-ss", f"{dur * (i + 0.5) / count:.2f}", "-i", str(Path(src).resolve()),
             "-frames:v", "1", "-q:v", "3", str(target)])
        if target.is_file():
            files.append(str(target))
    return files


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("--out", default=".ofa/media")
    ap.add_argument("--lang", default="auto")
    ap.add_argument("--caption-langs", default="en.*")
    ap.add_argument("--model", default="small")
    ap.add_argument("--timestamps", action="store_true")
    ap.add_argument("--allow-audio-download", action="store_true")
    ap.add_argument("--frames", type=int, default=0)
    ap.add_argument("--frames-only", action="store_true", help="local video only: extract frames and skip speech to text")
    a = ap.parse_args(argv)
    try:
        kind = classify(a.source)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    segments, method, language, media_path = [], None, a.lang, None
    if a.frames_only:
        if kind != "media":
            print("error: --frames-only needs a local video file", file=sys.stderr)
            return 2
        try:
            print(json.dumps({"method": "frames-only", "frames": extract_frames(Path(a.source), out, a.frames or 8)}))
            return 0
        except RuntimeError as e:
            print(f"error: {e}", file=sys.stderr)
            return 4
    try:
        if kind == "captions":
            segments = parse_captions(Path(a.source).read_text(encoding="utf-8", errors="replace"))
            method = "captions-file"
        elif kind == "url":
            cap = fetch_captions(a.source, out, a.caption_langs)
            if cap:
                segments = parse_captions(cap.read_text(encoding="utf-8", errors="replace"))
                method = "captions-yt-dlp"
            elif a.allow_audio_download:
                media_path = fetch_audio(a.source, out)
                if not media_path:
                    raise RuntimeError("audio download failed")
                segments, method, language = asr(media_path, out, a.model, a.lang)
            else:
                print("no captions found; rerun with --allow-audio-download to transcribe the audio", file=sys.stderr)
                return 3
        else:
            media_path = Path(a.source)
            segments, method, language = asr(to_wav(a.source, out), out, a.model, a.lang)
        frames = extract_frames(media_path, out, a.frames) if a.frames and media_path else []
    except RuntimeError as e:
        print(f"error: {e}", file=sys.stderr)
        return 4
    if not segments:
        print("error: transcript is empty", file=sys.stderr)
        return 5
    stem = re.sub(r"[^A-Za-z0-9._-]+", "_", Path(a.source).stem if kind != "url" else urlparse(a.source).netloc + "_" + Path(urlparse(a.source).path).name)[:60] or "media"
    txt = out / f"{stem}.transcript.txt"
    txt.write_text(format_transcript(segments, a.timestamps), encoding="utf-8")
    (out / f"{stem}.segments.json").write_text(json.dumps([{"start": round(s, 2), "text": t} for s, t in segments], ensure_ascii=False), encoding="utf-8")
    words = sum(len(t.split()) for _, t in segments)
    print(json.dumps({"method": method, "language": language, "words": words, "transcript": str(txt), "frames": frames}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
