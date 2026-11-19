# Instagram-Saves-Engine

This folder holds three things:

* **The saves sync:** `sync_saves.py` reads the posts saved on Instagram by `djboglemusic` and their collections, and writes `saves_djboglemusic.json` (tracked in git). `sync.log` is its log, kept from the first runs in 2026-10. The pipeline in `../ig_automation/` starts the sync about once a day and then downloads up to 10 of these posts a day. Run it by hand with `.venv/bin/python sync_saves.py` (`--dry-run` writes only the log, `--full` reads every collection again).
* **The Python environment (`.venv`)**, still in use. Do not delete or move it. Used by: `ig-pipeline.service`, `ig-comment-check.service`, the commands in `../ig_automation/README.md`, and `~/Work/piscripts/ig-archive-transcribe/fetch_transcribe.py`.
* **`archive/Instagram-Saves-Engine/`:** the old prototype code that used to live here (`sync.py`, `download_media.py`, `transcribe_audio.py`, `describe_video.py`, `generate_frames.py`, `export/`, `bench/`, its `readMe.md` and `todo.md`), moved there on 2026-11-17. Nothing runs it. `../ig_automation/` replaced it.
