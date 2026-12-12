---
name: video-search-index
description: Builds a searchable index over a video library using transcripts, scene detection and embeddings, returning timestamped results that jump to the moment.
category: media
triggers: [search videos, video search, index video library, find moment in video, transcript search, semantic video search, clip finder]
agents: [ai-engineering-master, backend-data-master, motion-master]
---
# Video search index

Text and visual search across many hours of video that answers with the exact clip and timestamp.

## When to use
- Finding B-roll or quotes in a large footage or podcast archive.
- Building in-product search over tutorials, lectures or meeting recordings.
- Auto-generating clip candidates for short-form repurposing.
- Checking where a topic or product name was mentioned.

## Steps
1. Inventory: for each file store id, path, duration, fps, resolution and a content hash (ffprobe plus `sha256sum`) so re-indexing skips unchanged files.
2. Transcribe with faster-whisper (`word_timestamps=True`, `vad_filter=True`); store segments with start, end, text and speaker if diarized.
3. Chunk text into 20 to 60 s windows with 5 to 10 s overlap, aligned to segment boundaries; keep start and end times on every chunk.
4. Detect shots: `scenedetect -i video.mp4 detect-adaptive list-scenes save-images` (PySceneDetect) to get shot boundaries and keyframes; alternatively ffmpeg `select='gt(scene,0.4)',showinfo`.
5. Embed: text chunks with a sentence-embedding model; keyframes with an image-text model such as an open CLIP variant via `open_clip`, so text queries can match visuals. Record model name and version per vector.
6. Store in a vector store (pgvector, FAISS, sqlite-vec or similar) with metadata: video id, start, end, type (speech or frame). Add a keyword index (full-text search) for exact names and codes.
7. Query: run hybrid search (keyword plus vector), merge with reciprocal rank fusion, group adjacent hits, and return video id, start time and a snippet. Deep-link with the player's time parameter.
8. Clip export: `ffmpeg -ss <start> -i video.mp4 -t <dur> -c:v libx264 -crf 18 -c:a aac clip.mp4`.
9. Respect access rules: index only content you have rights to process, keep permissions per video in metadata, and filter results by the requesting user's access. Treat transcripts of people as personal data where privacy laws apply.
10. Evaluate with 20 to 50 real queries and known answer timestamps; track recall at 5 and timestamp error.

## Checks (done when)
- Known-answer queries return the right video in the top 5 with timestamps within 10 s.
- Re-running the indexer on unchanged files does no work (hash check).
- Every vector row carries model name, version and time range.
- Results never include videos the requester cannot access.
- Exact-term queries (product codes, names) succeed through the keyword path.

## Pitfalls
- Indexing raw Whisper segments only; short fragments embed poorly, so window them.
- Mixing embeddings from different model versions in one index; re-embed on model change.
- Frame embeddings every second explode storage; use shot keyframes.
- Ignoring consent and retention rules for recorded meetings or customers.
