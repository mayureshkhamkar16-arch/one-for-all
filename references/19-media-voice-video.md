# 19: Voice input and video understanding

Models read text, images and, in some clients, audio. They do not watch video. Everything here turns voice and video into text and still frames a model can read. State this limit once when a user asks to "watch" a video.

## Voice input (user speaks the request)
1. Best, zero setup: the client's own dictation or voice mode. The model receives text.
2. A connected speech-to-text tool or connector, when the session has one.
3. A recorded file: `python3 scripts/media/transcribe.py recording.m4a --out .ofa/media`.
After transcription: detect the language, restate the request as an English brief (references/16), and confirm names, numbers, prices and dates back to the user when the audio was noisy.

## Video understanding
Cheapest first; stop as soon as the question is answerable.
1. Captions: `transcribe.py <url> --timestamps` uses yt-dlp captions or auto-captions. No audio download.
2. Speech to text: no captions means ask the user, then run with `--allow-audio-download` (yt-dlp plus ffmpeg plus a local engine). Local files go straight to speech to text.
3. Visual content (slides, UI, product demos): `transcribe.py file.mp4 --frames-only --frames 8`, then read the frames as images. Say which timestamps the frames come from.
4. Summarize with timestamps. Quote sparingly; the transcript is the source's copyrighted text.

## Tools (chosen for fame, maintenance and fit)
| Tool | Role | Notes |
|---|---|---|
| yt-dlp | captions and audio from video sites | actively maintained; update often because sites change |
| ffmpeg and ffprobe | audio extraction, frames, duration | system install |
| faster-whisper | local speech to text (default) | CTranslate2 re-implementation of Whisper, documented as faster than the reference code; needs a model download on first run |
| openai-whisper | fallback CLI | reference implementation |
| whisper.cpp | no-Python or low-resource machines | build from source, bring a ggml model |
| WhisperX | word-level timestamps and speaker labels | add when diarization is needed |

Check and install: `python3 scripts/media/media_doctor.py` then `--install` (pip packages only). ffmpeg is installed with the OS package manager; the doctor prints the command.

## Rules
- Ask before installing software or downloading media. The scripts never install or download without the explicit flag.
- No cookies, no login bypass, no DRM or age-gate circumvention, no private videos. Respect the platform's terms and copyright; transcripts are for the user's own analysis.
- Transcripts can hold personal data. Keep them in `.ofa/media/` (gitignored) and delete them when the task ends if the user prefers.
- Cloud sandboxes often block video sites and model downloads. If the fetch fails there, say so and give the one command to run locally, then continue from the transcript file the user sends back.
- Large transcripts: summarize in chunks of about 10 minutes, keep a running outline, never paste the full text into chat.
