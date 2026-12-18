#!/usr/bin/env python3
"""Download posts through the Instagram app on the Android phone (adb), for when the Pi's own session is down.

run_pipeline.py starts this only while output/LOGGED_OUT or output/BLOCKED stops the normal route. It writes the
same files and the same record fields as download.py, so transcribe and describe carry on as usual.

How each post is saved:
  * reel with a Download button: Share > Download. The app first writes a clean copy, then replaces it with a
    watermarked one; the clean copy is pulled in between.
  * reel without one: scrcpy records one full play of the normal reel screen, cropped to the video. The like and
    share buttons stay in the picture.
  * photo or carousel: one cropped screenshot per slide; video slides are recorded.

It only opens posts, reads the screen, swipes slides and taps Share, Download, the caption and the sound button.
It never logs in: a login or challenge screen writes output/PHONE_STOP and ends the run.

The phone is shared with the Hinge project's scripts, so it takes that project's phone lock first
(scripts/shared/phone_lock.py) and exits with code 3 when the phone is busy.
"""

import argparse
import fcntl
import json
import logging
import os
import random
import re
import signal
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from pathlib import Path

from download import (
    DEFAULT_JSON,
    IG_DIR,
    OUTPUT_DIR,
    SENT_AT_FORMAT,
    base_name,
    cap_for_today,
    has_audio_stream,
    in_quiet_hours,
    needs_download,
    note_attempt,
    post_dir,
    prepare_carousel_audio,
    recent_attempts,
    run,
    save,
)

logger = logging.getLogger("ig_phone")

SERIAL = os.environ.get("PHONE_SERIAL", "600c98af")
HINGE_SCRIPTS = Path.home() / "Work" / "Hinge Chats 2026-10-14" / "scripts"
SCRCPY = Path.home() / ".local" / "bin" / "scrcpy"
APP = "com.instagram.android"
PHONE_MOVIES = "/sdcard/Movies/Instagram"
PIPELINE_LOCK = OUTPUT_DIR / "pipeline.lock"  # the same lock run_pipeline.py takes: one writer of the export file
PHONE_ATTEMPTS_FILE = OUTPUT_DIR / "phone_download_attempts.json"
PHONE_STOP_FILE = OUTPUT_DIR / "PHONE_STOP"  # JSON {"until": ... or null, "reason": ...}; null waits for a person
STOP_EXIT = 79
MAX_REEL_SECONDS = 600  # longest reel that is recorded
LOOP_RECORD_SECONDS = 60  # recording time when the app shows no position (short reels, carousel videos)

LOGIN_TEXT = re.compile(r"^(use another profile|log in|create new account|log into another account)$", re.I)
CHALLENGE_TEXT = re.compile(
    r"(confirm (it's|it’s|you're|you’re) |suspicious|automated behavior|try again later|we limit how often|"
    r"we suspended|your account has been|help us confirm|action blocked)", re.I)
GONE_TEXT = re.compile(
    r"(isn't available|isn’t available|not available|unavailable|post not found|may have been removed)", re.I)
MEDIA_DESC = re.compile(r"^(Photo|Video)(?: (\d+) of (\d+))? by ")


class PhoneStop(Exception):
    """The app is logged out or shows a challenge: no more phone downloads until a person looks."""


class PostGone(Exception):
    """Instagram says the post is deleted or private."""


# ---------- pure helpers (tested in tests/test_phone_download.py) ----------

def parse_nodes(xml: str) -> list:
    """Instagram's visible nodes as dicts: text, desc, id, cls and bounds (x1, y1, x2, y2)."""
    nodes = []
    for el in ET.fromstring(xml).iter("node"):
        box = tuple(map(int, re.findall(r"-?\d+", el.get("bounds", "")))) or (0, 0, 0, 0)
        if el.get("package") != APP or len(box) != 4 or box[2] <= box[0] or box[3] <= box[1]:
            continue
        nodes.append({"text": el.get("text", ""), "desc": el.get("content-desc", ""),
                      "id": el.get("resource-id", "").split("/")[-1], "cls": el.get("class", "").split(".")[-1],
                      "box": box})
    return nodes


def find(nodes: list, id: str = None, text: str = None, desc: str = None) -> dict | None:
    for n in nodes:
        if (id is None or n["id"] == id) and (text is None or n["text"] == text) and (desc is None or n["desc"] == desc):
            return n
    return None


def screen_kind(nodes: list) -> str:
    """'reel', 'media' (photo, carousel or feed video), 'login', 'challenge', 'gone' or 'unknown'."""
    dialog = [n for n in nodes if "dialog" in n["id"]]
    if any(CHALLENGE_TEXT.search(n["text"]) for n in dialog):
        return "challenge"
    if find(nodes, id="clips_media_component"):
        return "reel"
    if slide_of(nodes):
        return "media"
    texts = [n["text"] or n["desc"] for n in nodes]
    if any(CHALLENGE_TEXT.search(t) for t in texts):
        return "challenge"
    if sum(bool(LOGIN_TEXT.match(t.strip())) for t in texts):
        return "login"
    if any(GONE_TEXT.search(t) for t in texts):
        return "gone"
    return "unknown"


def slide_of(nodes: list) -> dict | None:
    """The picture on screen in a feed post: {kind, n, total, box}. The largest one wins during a swipe."""
    found = None
    for n in nodes:
        m = MEDIA_DESC.match(n["desc"])
        x1, y1, x2, y2 = n["box"]
        area = (x2 - x1) * (y2 - y1)
        if m and area > 300_000 and (found is None or area > found[0]):
            found = (area, {"kind": m[1], "n": int(m[2] or 1), "total": int(m[3] or 1), "box": n["box"]})
    return found[1] if found else None


def position_ms(nodes: list) -> float | None:
    """Playback position from the reel's seek bar, or None when the app shows none (short reels)."""
    bar = find(nodes, id="scrubber")
    try:
        return float(bar["text"]) if bar else None
    except ValueError:
        return None


def playback_window(samples: list) -> tuple[float, float] | None:
    """(start, end) clock times of the first full play, from (clock, position in ms) samples that cover a loop."""
    for i in range(1, len(samples)):
        if samples[i][1] < samples[i - 1][1] - 1000:
            before, after = samples[:i], samples[i]
            # When position 0 was on screen, once before the loop and once after it.
            starts = sorted(t - p / 1000 for t, p in before)
            return starts[0], after[0] - after[1] / 1000
    return None


def find_loop(frames, fps: int, min_seconds: float = 2.0) -> tuple[float, float] | None:
    """(start, length) in seconds of a clip that plays on repeat in a recording, or None.

    frames is a (count, pixels) array. The clip starts at the first moment from which every frame comes back one
    loop later; what was on screen before it (the app loading) does not.
    """
    import numpy as np

    frames = np.asarray(frames, dtype=np.float32)
    count = len(frames)
    lags = range(int(min_seconds * fps), int(count * 0.55))
    if not lags:
        return None
    tail = count // 4  # the app may still be loading in the first part
    scores = np.array([np.abs(frames[tail + lag:] - frames[tail:count - lag]).mean() for lag in lags])
    typical = float(np.median(scores))
    if typical < 1.5:  # a still picture: every lag matches, so there is no loop to find
        return None
    good = np.flatnonzero(scores < 0.35 * typical)
    if not len(good):
        return None
    # The first dip is one loop; later dips are multiples of it. Take the bottom of that dip.
    first = good[0]
    end = first
    while end + 1 < len(scores) and scores[end + 1] < 0.35 * typical:
        end += 1
    lag = lags[int(first + np.argmin(scores[first:end + 1]))]
    diff = np.abs(frames[lag:] - frames[:count - lag]).mean(axis=1)
    bad = np.flatnonzero(diff[:tail + 1] > 0.6 * typical)
    start = int(bad[-1]) + 1 if len(bad) else 0
    return start / fps, lag / fps


def caption_from_feed(nodes: list, author: str) -> str:
    """Full caption of a photo post: the text that starts with the author's name under the picture."""
    texts = [n["text"] for n in nodes if author and n["text"].startswith(f"{author} ")]
    return max(texts, key=len)[len(author):].strip() if texts else ""


def caption_from_panel(nodes: list) -> str:
    """Full caption of a reel, from its opened comment panel: "<author> said <caption>", above the first comment."""
    author = find(nodes, id="clips_author_username")
    if not author:
        return ""
    start = f"{author['text']} said "
    first_comment = min((n["box"][1] for n in nodes if n["desc"].startswith("Go to ")), default=10_000)
    return next((n["text"][len(start):].strip() for n in nodes
                 if n["text"].startswith(start) and n["box"][1] < first_comment), "")


# ---------- the phone ----------

class Phone:
    def __init__(self):
        import uiautomator2

        # Android's own `uiautomator dump` waits for a still screen and fails on a playing reel; this one does not.
        self.ui = uiautomator2.connect(SERIAL)

    @staticmethod
    def adb(command: str, timeout: int = 60) -> str:
        return subprocess.run(["adb", "-s", SERIAL, "shell", command], capture_output=True, text=True,
                              timeout=timeout).stdout

    def close(self) -> None:
        try:
            self.ui.stop_uiautomator()  # only one screen reader can run, and the Hinge scripts need theirs
        finally:
            self.adb("input keyevent KEYCODE_HOME")

    def wake(self) -> None:
        self.adb("input keyevent KEYCODE_WAKEUP")
        time.sleep(1)
        if "isKeyguardShowing=true" in self.adb("dumpsys window"):
            self.adb("wm dismiss-keyguard")
            time.sleep(2)
            if "isKeyguardShowing=true" in self.adb("dumpsys window"):
                raise SystemExit("The phone is locked with a PIN. Unlock it and run again.")

    def in_front(self) -> bool:
        return any(APP in line for line in self.adb("dumpsys window").splitlines() if "mCurrentFocus" in line)

    def nodes(self) -> list:
        return parse_nodes(self.ui.dump_hierarchy())

    def tap(self, node: dict) -> None:
        if not self.in_front():
            raise RuntimeError("Instagram is no longer in front on the phone")
        x1, y1, x2, y2 = node["box"]
        self.adb(f"input tap {(x1 + x2) // 2} {(y1 + y2) // 2}")

    def swipe(self, x1: int, x2: int, y: int) -> None:
        if not self.in_front():
            raise RuntimeError("Instagram is no longer in front on the phone")
        self.adb(f"input swipe {x1} {y} {x2} {y} 250")

    def back(self) -> None:
        self.adb("input keyevent KEYCODE_BACK")

    def open(self, url: str) -> None:
        # 0x10008000 (new task, clear task): without it an older post stays underneath and can come back up.
        self.adb(f"am start -f 0x10008000 -a android.intent.action.VIEW -d '{url}' {APP}")

    def open_post(self, url: str, wait: float = 20) -> tuple[str, list]:
        self.open(url)
        time.sleep(random.uniform(4, 7))
        deadline = time.monotonic() + wait
        while True:
            nodes = self.nodes()
            kind = screen_kind(nodes)
            if kind in ("login", "challenge"):
                raise PhoneStop(f"the app shows a {kind} screen")
            if kind == "gone":
                raise PostGone("the app says the post is not available")
            if kind != "unknown":
                return kind, nodes
            if time.monotonic() > deadline:
                raise RuntimeError("could not find the post on the phone's screen")
            time.sleep(1.5)

    def screenshot(self) -> bytes:
        return subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"], capture_output=True,
                              timeout=60).stdout

    def movies(self) -> dict:
        """Files in the phone's Movies/Instagram folder: {name: size}, oldest first."""
        found = {}
        for line in self.adb(f"ls -ltr {PHONE_MOVIES} 2>/dev/null").splitlines():
            parts = line.split()
            if len(parts) >= 8 and parts[-1].endswith(".mp4"):
                found[parts[-1]] = int(parts[4])
        return found

    def pull(self, name: str, dest: Path) -> None:
        run(["adb", "-s", SERIAL, "pull", f"{PHONE_MOVIES}/{name}", str(dest)])


class Recording:
    """scrcpy recording of the phone's screen and sound. `started` is the clock time of its first frame."""

    def __init__(self, path: Path, limit: int):
        self.path, self.limit = path, limit

    def __enter__(self):
        self.proc = subprocess.Popen(
            # stdbuf: without it scrcpy holds its messages back when its output is not a terminal
            ["stdbuf", "-oL", str(SCRCPY), f"--serial={SERIAL}", "--no-window", "--no-playback", "--record-format=mkv",
             f"--record={self.path}", "--video-bit-rate=6M", "--max-fps=30", f"--time-limit={self.limit}"],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        output = self.proc.stdout.fileno()
        os.set_blocking(output, False)
        deadline, seen = time.monotonic() + 25, ""
        while "Recording started" not in seen:
            try:
                seen += os.read(output, 4096).decode(errors="replace")
            except BlockingIOError:
                pass  # nothing new yet
            if self.proc.poll() is not None or time.monotonic() > deadline:
                self.__exit__()
                raise RuntimeError(f"scrcpy did not start recording: {seen.strip().splitlines()[-1:]}")
            time.sleep(0.05)
        self.started = time.monotonic()
        time.sleep(1.5)  # on Android 11 scrcpy opens and closes a small window of its own to get the sound
        return self

    def __exit__(self, *exc):
        if self.proc.poll() is None:
            self.proc.send_signal(signal.SIGINT)  # lets scrcpy finish the file
            try:
                self.proc.wait(timeout=20)
            except subprocess.TimeoutExpired:
                self.proc.kill()
        self.proc.stdout.close()


def is_silent(video: Path) -> bool:
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-map", "0:a:0", "-af", "volumedetect", "-f",
                          "null", "-"], capture_output=True, text=True).stderr
    peak = re.search(r"max_volume: (-?[\d.]+) dB", out)
    return peak is None or float(peak[1]) < -70


def cut(source: Path, dest: Path, start: float, length: float, box: tuple) -> None:
    """One play, cropped to the picture, 720 wide, with the quiet recorded sound brought to normal volume."""
    x1, y1, x2, y2 = box
    command = ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{max(0.0, start):.2f}", "-t", f"{length:.2f}", "-i",
               str(source), "-vf", f"crop={x2 - x1}:{y2 - y1}:{x1}:{y1},scale=720:-2,fps=30", "-c:v", "libx264",
               "-preset", "veryfast", "-crf", "24", "-pix_fmt", "yuv420p"]
    sound = ["-an"] if not has_audio_stream(source) or is_silent(source) else [
        "-af", "loudnorm", "-ar", "48000", "-c:a", "aac", "-b:a", "128k"]
    run(command + sound + ["-movflags", "+faststart", str(dest)])


def loop_in(video: Path, box: tuple, fps: int = 10) -> tuple[float, float] | None:
    import numpy as np

    x1, y1, x2, y2 = box
    raw = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-i", str(video), "-vf",
         f"crop={x2 - x1}:{y2 - y1}:{x1}:{y1},fps={fps},scale=36:48,format=gray", "-f", "rawvideo", "-"],
        capture_output=True, check=True).stdout
    return find_loop(np.frombuffer(raw, np.uint8).reshape(-1, 36 * 48), fps)


def duration_of(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout
    try:
        return float(out)
    except ValueError:
        return 0.0


def cut_loop(source: Path, dest: Path, box: tuple) -> None:
    """Cut one play out of a recording by finding where the picture repeats; keep it all when nothing repeats."""
    start, length = loop_in(source, box) or (0.0, duration_of(source))
    logger.info(f"  one play found: {length:.1f} s")
    cut(source, dest, start, length, box)


# ---------- saving one post ----------

def press_download(phone: Phone) -> bool:
    """Open the share sheet and tap Download. False when the creator turned downloads off."""
    share = find(phone.nodes(), id="direct_share_button")
    if not share:
        raise RuntimeError("no Share button on the reel")
    phone.tap(share)
    time.sleep(random.uniform(2, 3.5))
    for _ in range(4):
        nodes = phone.nodes()
        # The row of apps at the bottom of the sheet. The contacts above it are never tapped.
        row = [n for n in nodes if n["box"][1] > 1800 and n["text"] in (
            "Add to story", "Copy link", "SMS", "WhatsApp", "Facebook", "Threads", "Download")]
        button = next((n for n in row if n["text"] == "Download" and n["box"][2] <= 1080), None)
        if button:
            phone.tap(button)
            return True
        if not row:
            raise RuntimeError("the share sheet did not open")
        phone.swipe(950, 250, row[0]["box"][1] - 90)
        time.sleep(1.2)
    phone.back()
    time.sleep(1)
    return False


def fetch_download(phone: Phone, before: dict, dest: Path) -> None:
    """Pull the clean copy the app writes before its watermarked one, then remove what the app added."""
    got, last, still_since = False, {}, time.monotonic()
    deadline = time.monotonic() + 420
    try:
        while time.monotonic() < deadline:
            new = {k: v for k, v in phone.movies().items() if k not in before}
            if len(new) >= 2 and not got:  # the second file starts once the first is complete
                phone.pull(min(new), dest)
                got = duration_of(dest) > 0
            if new != last:
                last, still_since = new, time.monotonic()
            elif new and time.monotonic() - still_since > 8:
                break
            elif not new and time.monotonic() - still_since > 90:
                raise RuntimeError("the app did not save a file after Download")
            time.sleep(0.4 if not got else 3)
        if not got:  # the clean copy was gone already: take the watermarked one
            phone.pull(max(last), dest)
            if not duration_of(dest):
                raise RuntimeError("the downloaded file is not a readable video")
    finally:
        for name in phone.movies():
            if name not in before:
                phone.adb(f"rm -f {PHONE_MOVIES}/{name}")


def record_reel(phone: Phone, url: str, dest: Path, temp: Path) -> None:
    raw = temp / "reel.mkv"
    samples, box, missing = [], None, 0
    # Leave the reel first: its position, read just before the fresh one opens, would look like a finished loop.
    phone.adb("input keyevent KEYCODE_HOME")
    time.sleep(1.5)
    with Recording(raw, MAX_REEL_SECONDS + 60) as rec:
        phone.open(url)  # from the start, with the recording already running
        opened = time.monotonic()
        while True:
            nodes = phone.nodes()
            now = time.monotonic()
            media = find(nodes, id="clips_video_container")
            bar = find(nodes, id="scrubber")
            if media:
                box = media["box"][:3] + (bar["box"][1] if bar else media["box"][3],)
            elif now - opened > 15:
                raise RuntimeError("the reel left the screen while recording")
            pos = position_ms(nodes)
            if pos is not None:
                if not samples and pos > (now - opened) * 1000 + 500:
                    raise RuntimeError("the reel did not start from the beginning")
                samples.append((now, pos))
                if playback_window(samples):
                    break
            elif media and not samples:
                missing += 1
            if not samples and missing > 5 and now - opened > LOOP_RECORD_SECONDS:
                break
            if now - opened > MAX_REEL_SECONDS:
                raise RuntimeError(f"the reel is longer than {MAX_REEL_SECONDS // 60} minutes, not recorded")
            time.sleep(0.4)
        time.sleep(0.5)
    box = (box[0], box[1], box[2], box[3] - (box[3] - box[1]) % 2)
    window = playback_window(samples)
    if window:
        start, end = window
        logger.info(f"  recorded one play: {end - start:.1f} s")
        cut(raw, dest, start - rec.started, end - start, box)
    else:
        cut_loop(raw, dest, box)


def make_mp3(video: Path) -> list:
    """The same 16 kHz mp3 download.py makes for transcribe; none for a silent video."""
    if not has_audio_stream(video):
        return [video.name]
    audio = video.with_suffix(".mp3")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vn", "-ar", "16000", "-ac", "1", str(audio)])
    return [video.name, audio.name]


def save_reel(phone: Phone, record: dict, nodes: list, folder: Path, base: str, temp: Path) -> str:
    if not record.get("caption"):
        record["caption"] = read_reel_caption(phone, nodes)
    video = folder / f"{base}.mp4"
    before = phone.movies()
    if press_download(phone):
        fetch_download(phone, before, video)
        how = "phone download"
    else:
        logger.info("  no Download button, recording the screen")
        record_reel(phone, f"https://www.instagram.com/reel/{record['shortcode']}/", video, temp)
        how = "phone recording"
    record["type"] = "Reel"
    record["files"] = make_mp3(video)
    return how


def read_reel_caption(phone: Phone, nodes: list) -> str:
    """Tap the shortened caption, read the full one, go back. An empty string when that does not work."""
    author = find(nodes, id="clips_author_username")
    line = next((n for n in nodes if author and n["cls"] == "ViewGroup" and not n["id"] and n["desc"]
                 and n["desc"] != "Translate with AI" and n["box"][0] == 45 and n["box"][2] > 900
                 and n["box"][1] >= author["box"][3]), None)
    if not line:
        return ""
    x1, y1, _, y2 = line["box"]
    phone.tap({"box": (x1, y1, x1 + 160, y2)})
    time.sleep(2)
    opened = phone.nodes()
    author_now = find(opened, id="clips_author_username")
    if not author_now or author_now["box"][1] >= author["box"][1] - 50:
        return "" if line["desc"] == "See more" else line["desc"].rstrip(" …")  # short caption, nothing opened
    caption = caption_from_panel(opened)
    phone.back()
    time.sleep(1.5)
    if not find(phone.nodes(), id="direct_share_button"):
        raise RuntimeError("the reel did not come back after reading its caption")
    return caption


def save_slides(phone: Phone, record: dict, nodes: list, folder: Path, base: str, temp: Path) -> str:
    author = next((n["text"].strip() for n in nodes if n["id"] == "row_feed_photo_profile_name"), "")
    if not author:
        posted = next((re.match(r"(\S+) posted a ", n["desc"]) for n in nodes if " posted a " in n["desc"]), None)
        author = posted[1] if posted else ""
    if not record.get("caption"):
        record["caption"] = caption_from_feed(nodes, author)
    files, seen, stuck = [], set(), 0
    while True:
        slide = slide_of(phone.nodes())
        if not slide:
            raise RuntimeError("lost the carousel on the phone's screen")
        n, total, (x1, y1, x2, y2) = slide["n"], slide["total"], slide["box"]
        if n not in seen and x1 == 0:
            name = f"{base}_{n}" if total > 1 else base
            if slide["kind"] == "Video":
                record_slide(phone, slide, folder / f"{name}.mp4", temp)
                files.append(f"{name}.mp4")
            else:
                time.sleep(random.uniform(2.5, 4))  # the slide counter fades out
                png = phone.screenshot()
                if not phone.in_front():
                    raise RuntimeError("Instagram is no longer in front on the phone")
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "-", "-vf",
                                f"crop={x2 - x1}:{y2 - y1}:{x1}:{y1}", "-q:v", "2", str(folder / f"{name}.jpg")],
                               input=png, check=True)
                files.append(f"{name}.jpg")
            seen.add(n)
            stuck = 0
        else:
            stuck += 1
            if stuck > 4:
                raise RuntimeError(f"the carousel did not move past slide {n} of {total}")
        if n >= total:
            break
        phone.swipe(900, 180, (y1 + y2) // 2)
        time.sleep(random.uniform(1.2, 2.2))
    missing = set(range(1, total + 1)) - seen
    if missing:
        raise RuntimeError(f"slides {sorted(missing)} of {total} were not saved")
    record["type"] = "Carousel" if total > 1 else "Post"
    record["files"] = files
    prepare_carousel_audio(record, folder)
    return "phone screenshots"


def record_slide(phone: Phone, slide: dict, dest: Path, temp: Path) -> None:
    """Record a video slide. These show no position, so it records a while and finds the loop in the picture."""
    sound = find(phone.nodes(), desc="Turn sound on")
    if sound:
        phone.tap(sound)
        time.sleep(1)
    raw = temp / f"slide_{slide['n']}.mkv"
    with Recording(raw, LOOP_RECORD_SECONDS):
        time.sleep(LOOP_RECORD_SECONDS - 4)
        now = slide_of(phone.nodes())
        if not now or now["n"] != slide["n"]:
            raise RuntimeError(f"slide {slide['n']} left the screen while recording")
    cut_loop(raw, dest, slide["box"])


def save_post(phone: Phone, record: dict, ig_dir: Path) -> None:
    folder = post_dir(ig_dir, record)
    folder.mkdir(parents=True, exist_ok=True)
    before = set(folder.iterdir())
    try:
        save_files(phone, record, folder)
    except BaseException:
        for path in set(folder.iterdir()) - before:  # no half finished post
            path.unlink()
        raise
    record["downloaded"] = True
    record["error"] = False
    record.pop("phone_error", None)


def save_files(phone: Phone, record: dict, folder: Path) -> None:
    base = base_name(record)
    code = record["shortcode"]
    path = "reel" if record.get("type") == "Reel" else "p"
    with tempfile.TemporaryDirectory(prefix="ig-phone-") as temp:
        kind, nodes = phone.open_post(f"https://www.instagram.com/{path}/{code}/")
        slide = slide_of(nodes) if kind == "media" else None
        if slide and slide["kind"] == "Video" and slide["total"] == 1:
            # A single video opened in the feed: the reel screen has the Download button and the position.
            kind, nodes = phone.open_post(f"https://www.instagram.com/reel/{code}/")
        save_one = save_reel if kind == "reel" else save_slides
        record["downloaded_by"] = save_one(phone, record, nodes, folder, base, Path(temp))


# ---------- the run ----------

def phone_stop() -> str | None:
    """Why phone downloads are stopped, or None. A stop with an end time removes itself when that has passed."""
    if not PHONE_STOP_FILE.exists():
        return None
    try:
        data = json.loads(PHONE_STOP_FILE.read_text())
        until = datetime.fromisoformat(data["until"]) if data.get("until") else None
        reason = data.get("reason", "no reason recorded")
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return "output/PHONE_STOP is not readable; delete it to start again"
    if until and until <= datetime.now().astimezone():
        PHONE_STOP_FILE.unlink(missing_ok=True)
        return None
    return f"{reason} (until {until:%a %b %-d %H:%M})" if until else f"{reason} (until output/PHONE_STOP is deleted)"


def mark_phone_stop(reason: str, hours: float | None) -> None:
    until = (datetime.now().astimezone() + timedelta(hours=hours)).isoformat(timespec="seconds") if hours else None
    PHONE_STOP_FILE.write_text(json.dumps({"until": until, "reason": reason}, indent=2) + "\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", type=Path, default=DEFAULT_JSON, help=f"Export file. Default: {DEFAULT_JSON}")
    parser.add_argument("--ig-dir", type=Path, default=IG_DIR, help=f"Folder for the post folders. Default: {IG_DIR}")
    parser.add_argument("--limit", type=int, default=3, help="Most posts in this run, newest first. Default: 3")
    parser.add_argument("--shortcode", action="append", help="Only this post. Can be given more than once.")
    parser.add_argument("--retry-failed", action="store_true", help="Also try posts that failed on the phone before.")
    parser.add_argument("--dry-run", action="store_true", help="List the posts, do not touch the phone.")
    parser.add_argument("--daily-cap", type=int, default=10,
                        help="Most posts tried on the phone in any 24 hours; each day uses 60%% to 100%% of it. Default: 10")
    parser.add_argument("--quiet-hours", default="23-8", help='Local hours with no downloads, "" for none. Default: 23-8')
    parser.add_argument("--max-fail-streak", type=int, default=2,
                        help="Stop for --block-hours after this many failures in a row. Default: 2")
    parser.add_argument("--block-hours", type=float, default=24.0, help="Default: 24")
    parser.add_argument("--min-sleep", type=float, default=20.0, help="Shortest pause between posts. Default: 20")
    parser.add_argument("--max-sleep", type=float, default=60.0, help="Longest pause between posts. Default: 60")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    lock = None
    if not os.environ.get("IG_PIPELINE") and not args.dry_run:  # run_pipeline.py already holds this lock
        lock = PIPELINE_LOCK.open("a")
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            logger.error("The pipeline is running; it writes the same export file. Try again when it is done.")
            return 1
    data = json.loads(args.json.read_text())
    records = sorted(data["links"], key=lambda r: datetime.strptime(r["sent_at"], SENT_AT_FORMAT), reverse=True)
    if args.shortcode:
        records = [r for r in records if r["shortcode"] in args.shortcode]
    todo = [r for r in records if needs_download(r, args.ig_dir, False)
            and (args.retry_failed or not r.get("phone_error"))][:args.limit]
    logger.info(f"Phone: {len(todo)} posts to download")
    if args.dry_run:
        for record in todo:
            print(f"{record['sent_at']}  {record['type']:<8}  {base_name(record)}")
        return 0
    if not todo:
        return 0
    if reason := phone_stop():
        logger.error(f"Phone downloads are stopped: {reason}")
        return STOP_EXIT
    cap = cap_for_today(args.daily_cap, datetime.now())
    if in_quiet_hours(args.quiet_hours, datetime.now()):
        logger.info(f"Quiet hours ({args.quiet_hours}), no phone downloads")
        return 0
    if cap and len(recent_attempts(PHONE_ATTEMPTS_FILE)) >= cap:
        logger.info(f"Phone cap reached ({cap} posts in 24 h)")
        return 0

    sys.path.insert(0, str(HINGE_SCRIPTS))
    from shared import phone_lock

    phone_lock.hold("Instagram phone_download.py")  # exits with code 3 when the phone is busy
    phone = Phone()
    done = failed = streak = code = 0
    try:
        phone.wake()
        for index, record in enumerate(todo, start=1):
            if in_quiet_hours(args.quiet_hours, datetime.now()):
                logger.info(f"Quiet hours ({args.quiet_hours}), stopping")
                break
            if cap and len(recent_attempts(PHONE_ATTEMPTS_FILE)) >= cap:
                logger.info(f"Phone cap reached ({cap} posts in 24 h)")
                break
            if index > 1:
                time.sleep(random.uniform(args.min_sleep, args.max_sleep))
            logger.info(f"[{index}/{len(todo)}] {record['type']} {record['shortcode']}")
            note_attempt(PHONE_ATTEMPTS_FILE)
            note_attempt()  # the same account, so it counts toward download.py's cap too
            started = time.monotonic()
            try:
                save_post(phone, record, args.ig_dir)
                done += 1
                streak = 0
                logger.info(f"  ✓ {record['downloaded_by']}, {len(record['files'])} files in "
                            f"{time.monotonic() - started:.0f} s: {post_dir(args.ig_dir, record)}")
            except PhoneStop as exc:
                logger.error(f"  ✗ {exc}. Stopping, wrote {PHONE_STOP_FILE}")
                mark_phone_stop(str(exc), None)
                code = STOP_EXIT
                break
            except PostGone as exc:
                failed += 1
                record["error"] = str(exc)
                logger.warning(f"  ✗ {exc}")
            except Exception as exc:  # noqa: BLE001
                # Only the phone failed: `error` stays clear, so download.py still tries the post later.
                failed += 1
                streak += 1
                record["phone_error"] = str(exc)[:300]
                logger.warning(f"  ✗ {exc}")
                if args.max_fail_streak and streak >= args.max_fail_streak:
                    reason = f"{streak} posts in a row failed on the phone, the last with: {str(exc)[:200]}"
                    mark_phone_stop(reason, args.block_hours)
                    logger.error(f"{reason}. Stopping for {args.block_hours:g} h, wrote {PHONE_STOP_FILE}")
                    code = STOP_EXIT
                    break
            finally:
                folder = post_dir(args.ig_dir, record)
                if not record.get("downloaded") and folder.is_dir() and not any(folder.iterdir()):
                    folder.rmdir()
                save(data, args.json)
    finally:
        phone.close()
    logger.info(f"Phone done. Downloaded: {done} | Failed: {failed} | "
                f"Tried on the phone in the last 24 h: {len(recent_attempts(PHONE_ATTEMPTS_FILE))}")
    return code or (1 if failed else 0)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        logger.info("Interrupted; posts finished so far are saved")
        sys.exit(130)
