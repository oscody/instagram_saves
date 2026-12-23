#!/usr/bin/env python3
"""Download the media of the posts in an export file into one folder per post.

Paced so Instagram does not flag the account (it blocked it on 2026-10-08 and again on 2026-10-16): at most
--daily-cap posts in any 24 hours (each day picks a lower cap at random, down to 60% of it), 20 to 60 seconds
between posts, none during --quiet-hours. When Instagram logs the session out or asks for a security check it
writes output/LOGGED_OUT and stops. run_pipeline.py tests the session again by itself (recheck_logged_out) after
Instagram was opened in Firefox, or once a day, and removes the file when it works. When --max-fail-streak posts in
a row fail it first checks the network and asks Instagram for a post that worked before; only when that fails too
is it a block (on 2026-10-16 every post failed with HTTP 400 for four hours before the logout), and it writes
output/BLOCKED so no download or chat read starts for --block-hours.
"""

import argparse
import json
import logging
import random
import re
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
import wave
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

import requests

from export_chat_links import (
    DM_API_BASE,
    FIREFOX_PROFILE,
    HEADERS,
    OUTPUT_DIR,
    SENT_AT_FORMAT,
    dm_api_get,
    dm_headers,
    load_firefox_cookies,
    media_to_link,
)

logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    level=logging.INFO,
)
logger = logging.getLogger("ig_download")

DEFAULT_JSON = OUTPUT_DIR / "iambogle.json"
# The second source: posts saved on Instagram, written by ../Instagram-Saves-Engine/sync_saves.py. Its records
# have the same format. A saved post that is also in the chat file has `in_chat` set and is left to the chat file.
SAVES_JSON = Path(__file__).resolve().parent.parent / "Instagram-Saves-Engine" / "saves_djboglemusic.json"
SAVES_DAILY = 10  # most saved posts downloaded in any 24 hours; they also count toward --daily-cap
SAVES_ATTEMPTS_FILE = OUTPUT_DIR / "saves_download_attempts.json"
FOLDER_RE = re.compile(r"^\d{4}-\d{2}-\d{2}_\d{4}_(.+)$")
IG_DIR = Path(__file__).resolve().parent.parent / "IG"
TITLE_MAX_CHARS = 50
LOGGED_OUT_FILE = OUTPUT_DIR / "LOGGED_OUT"
LOGGED_OUT_EXIT = 77  # tells run_pipeline.py to stop everything
BLOCKED_FILE = OUTPUT_DIR / "BLOCKED"  # JSON {"until": ..., "reason": ...}; removed by itself once "until" passes
BLOCKED_EXIT = 78  # tells run_pipeline.py to stop everything until the cooldown ends
ATTEMPTS_FILE = OUTPUT_DIR / "download_attempts.json"  # when each post was tried, for the daily cap
CAP_RETRY_FILE = OUTPUT_DIR / "download_cap_retry.json"
NETWORK_WAIT = 600  # longest wait for the network to come back, in seconds

# Errors that can mean Instagram sent the request to its login page or a challenge. A single broken post can
# also fail like this, so the session is checked before the run stops.
LOGIN_SIGNS = (
    "exceeded 30 redirects", "failed to parse json", "login required", "login_required", "checkpoint",
    "challenge", "rate-limit", "rate limit", "please wait a few minutes", "http error 401", "http error 403",
    "http error 429", "http 401", "http 403", "http 429",
)
NETWORK_SIGNS = (
    "failed to resolve", "nameresolutionerror", "temporary failure in name resolution", "max retries exceeded",
    "connection reset", "connection aborted", "network is unreachable", "timed out", "read timed out",
    # curl (yt-dlp's transport) words it differently: (6) DNS, (7) no connection, (28) timeout
    "could not resolve host", "couldn't resolve host", "curl: (6)", "curl: (7)", "curl: (28)",
)
SHORTCODE_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--json",
        type=Path,
        default=DEFAULT_JSON,
        help=f"Export file to read and update. Default: {DEFAULT_JSON}",
    )
    parser.add_argument(
        "--ig-dir",
        type=Path,
        default=IG_DIR,
        help=f"Folder that holds one subfolder per post. Default: {IG_DIR}",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Download at most N posts (the newest that still need it).",
    )
    parser.add_argument(
        "--retry-failed",
        action="store_true",
        help="Also try posts whose error field is set.",
    )
    parser.add_argument(
        "--shortcode",
        action="append",
        help="Only consider this post. Can be given more than once.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="List the posts that would be downloaded, then stop.",
    )
    parser.add_argument(
        "--firefox-profile",
        default=str(FIREFOX_PROFILE),
        help=f"Firefox profile to read the Instagram login cookies from. Default: {FIREFOX_PROFILE}",
    )
    parser.add_argument("--min-sleep", type=float, default=20.0, help="Minimum pause between posts, in seconds. Default: 20")
    parser.add_argument("--max-sleep", type=float, default=60.0, help="Maximum pause between posts, in seconds. Default: 60")
    parser.add_argument(
        "--daily-cap",
        type=int,
        default=40,
        help="Most posts tried in any 24 hours, counting every run. Each day uses a random cap between 60%% and "
        "100%% of it, so the volume is not the same every day. 0 turns the cap off. Default: 40",
    )
    parser.add_argument(
        "--source-cap",
        type=int,
        default=0,
        help="A second cap for this export file only: most of its posts tried in any 24 hours, counted in "
        "--source-attempts. Used for the saves file (10 a day). Posts still count toward --daily-cap. Default: 0 (off)",
    )
    parser.add_argument("--source-attempts", type=Path, default=SAVES_ATTEMPTS_FILE,
                        help=f"Where --source-cap counts its tries. Default: {SAVES_ATTEMPTS_FILE}")
    parser.add_argument(
        "--max-fail-streak",
        type=int,
        default=2,
        help="Stop and write output/BLOCKED after this many posts in a row fail. 0 turns it off. Default: 2",
    )
    parser.add_argument(
        "--block-hours",
        type=float,
        default=24.0,
        help="How long output/BLOCKED keeps every Instagram request stopped. Default: 24",
    )
    parser.add_argument(
        "--quiet-hours",
        default="23-8",
        help="Local hours with no downloads, START-END. Empty turns it off. Default: 23-8 (11 pm to 8 am)",
    )
    return parser.parse_args()


def classify(error: str) -> str:
    """'login' (maybe logged out or blocked), 'network' (the Pi is offline) or 'post' (only this post failed)."""
    text = error.lower()
    if any(sign in text for sign in NETWORK_SIGNS):
        return "network"
    if any(sign in text for sign in LOGIN_SIGNS):
        return "login"
    return "post"


# What a stop that needs a person is called, and what the person has to do. Both go into output/LOGGED_OUT and
# from there into the Telegram alert.
RESTARTS = ("Downloads start again by themselves on the next run after that (runs are every 2 hours, 8 am to 10 pm); "
            "there is no file to delete.")
STOP_TEXT = {
    "login": ("Instagram logged the Pi out", f"Log in to instagram.com in Firefox on the Pi. {RESTARTS}"),
    "challenge": ("Instagram wants a security check",
                  f"Open instagram.com in Firefox on the Pi and complete the check it shows. {RESTARTS}"),
}
RECHECK_FILE = OUTPUT_DIR / "session_recheck.json"  # when the stopped session was last tested, and the answer
RECHECK_HOURS = 24  # a stopped session is tested again this often, with one request
RECHECK_MIN_HOURS = 3  # shortest gap between two tests, also when Instagram was opened in Firefox in between
MAX_STREAK_PASSES = 2  # failure streaks per run that may pass as "the posts failed on their own"


def classify_answer(status: int, text: str, location: str = "") -> tuple[str, str]:
    """What Instagram's answer to a media info request means: (state, a short description of the answer).

    States: 'ok', 'gone' (this post is deleted or private), 'login', 'challenge' (a security check), 'wait'
    (rate limited) and 'unknown' (an answer this script does not know, such as the error page of 2026-12-16).
    """
    if location:
        place = location.lower()
        state = ("login" if "login" in place else "challenge" if "challenge" in place or "checkpoint" in place
                 else "unknown")
        return state, f"redirect to {location.split('?')[0]}"
    try:
        data = json.loads(text)
    except ValueError:
        data = None
    if not isinstance(data, dict):
        if status in (401, 403):
            return "login", f"HTTP {status}"
        if status == 429:
            return "wait", "HTTP 429"
        return "unknown", f"HTTP {status} with {'a web page' if '<html' in text[:2000].lower() else 'no JSON'}"
    if status == 200 and data.get("items"):
        return "ok", "HTTP 200 with the post"
    message = " ".join(str(data.get(key) or "") for key in ("message", "error_title", "error_type")).strip()
    low, detail = message.lower(), f"HTTP {status}: {message[:120] or 'no message'}"
    if "challenge" in low or "checkpoint" in low or data.get("challenge") or data.get("checkpoint_url"):
        return "challenge", detail
    if "login_required" in low or "logged out" in low or data.get("require_login") or status in (401, 403):
        return "login", detail
    if status == 429 or "wait a few minutes" in low or "rate limit" in low:
        return "wait", detail
    if status == 200 or "not found" in low or "unavailable" in low:
        return "gone", detail
    return "unknown", detail


def known_good(links: list, count: int = 2) -> list:
    """Posts that downloaded before, for check_session."""
    return [r for r in links if r.get("downloaded") and r.get("files") and not r.get("error")][:count]


def check_session(cookies: dict, good: list) -> tuple[str, str]:
    """Ask Instagram for a post that worked before, without following redirects: (state, detail).

    States as in classify_answer, plus 'network'. One request; a second one only when the first post turns out
    to be gone. Two good posts both gone is what a block looks like, so that is 'unknown', not 'ok'.
    """
    if not good:
        return "unknown", "no downloaded post to check with"
    for record in good[:2]:
        path = f"/media/{media_id(record['shortcode'])}/info/"
        try:
            resp = requests.get(f"{DM_API_BASE}{path}", headers=dm_headers(cookies), cookies=cookies, timeout=20,
                                allow_redirects=False)
        except requests.RequestException as exc:
            return "network", f"could not connect ({short_error(exc)[:120]})"
        state, detail = classify_answer(resp.status_code, resp.text,
                                        resp.headers.get("Location", "") if resp.is_redirect else "")
        if state != "gone":
            return state, detail
    return "unknown", f"posts that downloaded before now come back as gone ({detail})"


def after_streak(online: bool, state: str, passes: int) -> str:
    """What to do when posts failed in a row: 'network' (wait for it), 'stop' (a person is needed), 'carry_on'
    (Instagram answers normally, so the posts failed on their own) or 'block' (cool down)."""
    if not online or state == "network":
        return "network"
    if state in STOP_TEXT:
        return "stop"
    if state == "ok" and passes < MAX_STREAK_PASSES:
        return "carry_on"
    return "block"


def mark_logged_out(detail: str, state: str = "login") -> None:
    headline, action = STOP_TEXT[state]
    LOGGED_OUT_FILE.write_text(f"{datetime.now():%Y-%m-%d %H:%M} {headline} ({detail})\n{action}\n")
    RECHECK_FILE.unlink(missing_ok=True)


def last_instagram_visit(profile: str = str(FIREFOX_PROFILE)) -> datetime | None:
    """When instagram.com was last opened in Firefox, from a copy of its history. None when that cannot be read."""
    with tempfile.TemporaryDirectory(prefix="ig-places-") as temp:
        try:
            for suffix in ("", "-wal"):  # Firefox keeps its newest history in the -wal file while it is open
                source = Path(profile) / f"places.sqlite{suffix}"
                if source.exists():
                    shutil.copy(source, temp)
            db = sqlite3.connect(Path(temp) / "places.sqlite")
            try:
                newest = db.execute(
                    "select max(v.visit_date) from moz_historyvisits v join moz_places p on p.id = v.place_id "
                    "where p.url like 'https://www.instagram.com/%'").fetchone()[0]
            finally:
                db.close()
        except (OSError, sqlite3.Error):
            return None
    return datetime.fromtimestamp(newest / 1e6) if newest else None


def recheck_due(stopped: datetime, checked: datetime | None, visited: datetime | None, now: datetime) -> str | None:
    """Why the stopped session should be tested now, or None."""
    last = max(stopped, checked) if checked else stopped
    hours = (now - last).total_seconds() / 3600
    if visited and visited > last and hours >= (RECHECK_MIN_HOURS if checked else 0):
        return "Instagram was opened in Firefox since the last check"
    if hours >= RECHECK_HOURS:
        return f"{RECHECK_HOURS} hours have passed since the last check"
    return None


def last_recheck() -> tuple[datetime | None, str]:
    try:
        data = json.loads(RECHECK_FILE.read_text())
        return datetime.fromisoformat(data["at"]), str(data.get("result", ""))
    except (OSError, ValueError, KeyError, TypeError):
        return None, ""


def recheck_logged_out(profile: str = str(FIREFOX_PROFILE), now: datetime | None = None) -> bool:
    """Test a stopped session again when that is due, and remove output/LOGGED_OUT when it works. True when removed.

    Before 2026-12-18 nothing looked again: 47 runs in a row stopped at the file after a new login on Dec 10.
    """
    if not LOGGED_OUT_FILE.exists():
        return False
    now = now or datetime.now()
    stopped = datetime.fromtimestamp(LOGGED_OUT_FILE.stat().st_mtime)
    why = recheck_due(stopped, last_recheck()[0], last_instagram_visit(profile), now)
    if not why:
        return False
    try:
        cookies = load_firefox_cookies(profile)
    except Exception as exc:  # noqa: BLE001
        logger.info(f"Stopped session not tested: {short_error(exc)}")  # no session cookie, so nothing to test
        return False
    good = []
    for path in (DEFAULT_JSON, SAVES_JSON):
        try:
            good += known_good(json.loads(path.read_text())["links"])
        except (OSError, ValueError, KeyError):
            pass
    state, detail = check_session(cookies, good)
    logger.info(f"Stopped session tested again ({why}): {state}, {detail}")
    if state == "network":
        return False  # not a real test; the next run tries again
    if state == "ok":
        LOGGED_OUT_FILE.unlink(missing_ok=True)
        RECHECK_FILE.unlink(missing_ok=True)
        return True
    if state in STOP_TEXT and STOP_TEXT[state][0] not in LOGGED_OUT_FILE.read_text(errors="replace"):
        mark_logged_out(detail, state)  # the problem changed, for example a security check after the new login
    RECHECK_FILE.write_text(json.dumps({"at": now.isoformat(timespec="seconds"), "result": f"{state}: {detail}"}) + "\n")
    return False


def network_up() -> bool:
    try:
        socket.gethostbyname("www.instagram.com")
        return True
    except OSError:
        return False


def wait_for_network(max_wait: int) -> bool:
    started = time.monotonic()
    while time.monotonic() - started < max_wait:
        if network_up():
            return True
        time.sleep(30)
    return network_up()


def in_quiet_hours(spec: str, now: datetime) -> bool:
    if not spec:
        return False
    start, end = (int(part) for part in spec.split("-"))
    hour = now.hour
    return start <= hour < end if start < end else hour >= start or hour < end


def blocked_until() -> datetime | None:
    """End of the cooldown in output/BLOCKED, or None when there is none. An expired cooldown is removed."""
    try:
        until = datetime.fromisoformat(json.loads(BLOCKED_FILE.read_text())["until"])
    except FileNotFoundError:
        return None
    except (OSError, ValueError, KeyError, TypeError):
        # An unreadable file still blocks, for one more cooldown counted from its last change.
        until = datetime.fromtimestamp(BLOCKED_FILE.stat().st_mtime).astimezone() + timedelta(hours=24)
    if until.tzinfo is None:
        until = until.astimezone()
    if until <= datetime.now().astimezone():
        BLOCKED_FILE.unlink(missing_ok=True)
        return None
    return until


def mark_blocked(reason: str, hours: float) -> datetime:
    until = (datetime.now().astimezone() + timedelta(hours=hours)).replace(microsecond=0)
    tmp = BLOCKED_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps({"until": until.isoformat(), "reason": reason}, indent=2) + "\n")
    tmp.replace(BLOCKED_FILE)
    return until


def cap_for_today(daily_cap: int, today: datetime) -> int:
    """Between 60% and 100% of --daily-cap, the same all day, so the daily volume changes from day to day."""
    if not daily_cap:
        return 0
    return max(1, round(daily_cap * random.Random(f"cap-{today:%Y-%m-%d}").uniform(0.6, 1.0)))


def recent_attempts(path: Path = None) -> list:
    """Times (epoch seconds) of the posts tried in the last 24 hours."""
    try:
        times = json.loads((path or ATTEMPTS_FILE).read_text())
    except (OSError, ValueError):
        times = []
    cutoff = time.time() - 24 * 3600
    return [t for t in times if t > cutoff]


def cap_reopens(attempts: list, cap: int, room: int = 1) -> float:
    """When (epoch seconds) the cap has room for `room` more posts: enough old tries are over 24 hours old.

    With more tries than the cap (yesterday's cap was higher), the oldest one alone ageing out is not enough.
    Asking for room for the whole batch stops a wake-up for every single post: yesterday's posts were tried
    about a minute apart, so their slots also reopen a minute apart.
    """
    times = sorted(attempts)
    return times[min(max(len(times) - cap + room - 1, 0), len(times) - 1)] + 24 * 3600


def note_attempt(path: Path = None) -> None:
    path = path or ATTEMPTS_FILE
    times = recent_attempts(path) + [time.time()]
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(times))
    tmp.replace(path)


def next_allowed_time(slot: datetime, quiet_hours: str) -> datetime:
    """Move a cap reopening time out of quiet hours while preserving its local timezone."""
    if not quiet_hours or not in_quiet_hours(quiet_hours, slot):
        return slot
    start, end = (int(part) for part in quiet_hours.split("-"))
    today_at_end = slot.replace(hour=end, minute=0, second=0, microsecond=0)
    if start > end and slot.hour >= start:
        return today_at_end + timedelta(days=1)
    return today_at_end


def save_cap_retry(slot: datetime, quiet_hours: str) -> datetime:
    retry_at = next_allowed_time(slot, quiet_hours)
    CAP_RETRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = CAP_RETRY_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps({"next_attempt_at": retry_at.isoformat(), "reason": "rolling 24 hour download cap"}, indent=2) + "\n")
    tmp.replace(CAP_RETRY_FILE)
    return retry_at


def make_title(caption: str) -> str:
    """First caption line without hashtags, mentions, emoji and symbols, cut to about 50 characters."""
    line = next((l for l in (caption or "").splitlines() if l.strip()), "")
    line = re.sub(r"[#@][\w.]+", " ", line)
    line = re.sub(r"[^\w\s]|_", "", line)
    words = line.split()
    title = ""
    for word in words:
        candidate = f"{title} {word}".strip()
        if len(candidate) > TITLE_MAX_CHARS:
            break
        title = candidate
    if not title and words:
        title = words[0][:TITLE_MAX_CHARS]
    return title


def post_dir(ig_dir: Path, record: dict) -> Path:
    """The post's folder, named by when it was shared so folders sort in date order.

    For example IG/2026-10-05_2332_DeArCx4K4x6 (24 hour time, local).
    """
    sent_at = datetime.strptime(record["sent_at"], SENT_AT_FORMAT)
    folder = ig_dir / f"{sent_at:%Y-%m-%d_%H%M}_{record['shortcode']}"
    if folder.exists():
        return folder
    # A post has one folder, whichever list it came from: if another source already made one (a saved post
    # later shared in the chat, or the other way round), that folder is used and nothing is downloaded twice.
    return existing_dir(ig_dir, record["shortcode"]) or folder


_folder_index: dict = {}


def existing_dir(ig_dir: Path, shortcode: str) -> Optional[Path]:
    """The folder a post already has under any date, or None. The index is rebuilt when IG/ changes."""
    try:
        stamp = ig_dir.stat().st_mtime_ns
    except OSError:
        return None
    cached = _folder_index.get(ig_dir)
    if not cached or cached[0] != stamp:
        index = {}
        for entry in ig_dir.iterdir():
            match = FOLDER_RE.match(entry.name)
            if match and entry.is_dir():
                index.setdefault(match.group(1), entry)
        cached = _folder_index[ig_dir] = (stamp, index)
    return cached[1].get(shortcode)


def base_name(record: dict) -> str:
    title = make_title(record.get("caption", ""))
    return f"{record['shortcode']} - {title}" if title else record["shortcode"]


def media_id(shortcode: str) -> int:
    number = 0
    for char in shortcode[:11]:
        number = number * 64 + SHORTCODE_ALPHABET.index(char)
    return number


def files_present(record: dict, folder: Path) -> bool:
    files = record.get("files") or []
    return bool(files) and all((folder / name).exists() for name in files)


def needs_download(record: dict, ig_dir: Path, retry_failed: bool) -> bool:
    if record.get("in_chat"):  # a saved post the chat file already has: the chat file's run handles it
        return False
    if record.get("error") and not retry_failed:
        return False
    if not record.get("downloaded"):
        return True
    # Trust the folder: a post marked downloaded whose files are gone is downloaded again.
    return not files_present(record, post_dir(ig_dir, record))


def run(cmd: list) -> None:
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        lines = [l.strip() for l in (result.stderr or result.stdout).splitlines() if l.strip()]
        # A bare "ERROR:" line says nothing (yt-dlp prints one when the connection drops mid-download), so the
        # message keeps the last ERROR line that has text, or else the last few lines of output.
        errors = [l for l in lines if "ERROR" in l and l.rstrip(":").strip() not in ("ERROR", "")]
        detail = errors[-1] if errors else " | ".join(lines[-3:])
        raise RuntimeError(detail or f"{cmd[0]} exited with code {result.returncode}")


def download_video(record: dict, folder: Path, base: str, firefox_profile: str) -> list:
    """Reel or single video: yt-dlp for the mp4, ffmpeg for the mp3 that transcribe uses."""
    video = folder / f"{base}.mp4"
    audio = folder / f"{base}.mp3"
    run([
        sys.executable, "-m", "yt_dlp",
        "--cookies-from-browser", f"firefox:{firefox_profile}",
        # Look like Firefox, the browser the cookies come from, not like a Python script.
        "--impersonate", "firefox",
        # The share in the chat often has no caption; the info file has the real one.
        "--write-info-json",
        "--remux-video", "mp4",
        "--no-playlist",
        "--quiet", "--no-warnings",
        "--force-overwrites",
        # Titles hold only letters, digits and spaces, so there is no "%" to escape.
        "--output", str(folder / f"{base}.%(ext)s"),
        record["url"],
    ])
    info_file = folder / f"{base}.info.json"
    if info_file.exists():
        try:
            caption = json.loads(info_file.read_text()).get("description") or ""
        except ValueError:
            caption = ""
        info_file.unlink()
        if caption and not record.get("caption"):
            record["caption"] = caption
    if not video.exists():
        raise RuntimeError("yt-dlp finished but wrote no mp4")
    return with_mp3(video)


def with_mp3(video: Path) -> list:
    """The video plus the 16 kHz mp3 that transcribe uses."""
    audio = video.with_suffix(".mp3")
    # Some Reels are silent (Instagram serves only a video stream), so there is nothing to transcribe.
    if not has_audio_stream(video):
        audio.unlink(missing_ok=True)
        return [video.name]
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vn", "-ar", "16000", "-ac", "1", str(audio)])
    return [video.name, audio.name]


def download_video_from_api(record: dict, folder: Path, base: str, cookies: dict) -> list:
    """The second route for a reel, for when yt-dlp fails: the video link from the app API's media info."""
    info = dm_api_get(cookies, f"/media/{media_id(record['shortcode'])}/info/")
    items = info.get("items") or []
    if not items:
        raise RuntimeError("Post not found (deleted or private)")
    caption = media_to_link(items[0])["caption"]
    if caption and not record.get("caption"):
        record["caption"] = caption
    if items[0].get("media_type") != 2:
        raise RuntimeError("the app API does not list this post as a video")
    files = download_images(items[0], folder, base)
    if not files[0].endswith(".mp4"):
        raise RuntimeError("the app API gave no video link")
    return with_mp3(folder / files[0])


def has_audio_stream(video: Path) -> bool:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(video)],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe could not read {video.name}")
    return bool(result.stdout.strip())


def prepare_carousel_audio(record: dict, folder: Path) -> bool:
    """Extract local video-slide audio in slide order for the existing transcription stage.

    One combined MP3 keeps the post-level transcript contract. Source offsets are
    retained in the record; silent slides are omitted. No Instagram requests.
    Returns True only when new audio was prepared.
    """
    if record.get("type") != "Carousel":
        return False
    files = record.get("files") or []
    existing = next((name for name in files if name.endswith(".mp3")), None)
    if existing and (folder / existing).exists():
        return False
    videos = [folder / name for name in files if name.endswith(".mp4")]
    sources = [video for video in videos if has_audio_stream(video)]
    if not sources:
        return False
    audio = folder / f"{record['shortcode']}_carousel_audio.mp3"
    offsets = []
    with tempfile.TemporaryDirectory(prefix=".carousel-audio-", dir=folder) as temp:
        temp = Path(temp)
        combined = temp / "combined.wav"
        frames_written = 0
        with wave.open(str(combined), "wb") as output:
            output.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
            for index, video in enumerate(sources):
                clip = temp / f"{index}.wav"
                run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video),
                     "-map", "0:a:0", "-vn", "-ar", "16000", "-ac", "1",
                     "-c:a", "pcm_s16le", str(clip)])
                start = frames_written / 16000
                with wave.open(str(clip), "rb") as source:
                    frames_written += source.getnframes()
                    while chunk := source.readframes(65536):
                        output.writeframesraw(chunk)
                offsets.append({"file": video.name, "start_seconds": start,
                                "end_seconds": frames_written / 16000})
            # wave writes the final frame count when the output is closed.
        prepared = temp / "combined.mp3"
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(combined),
             "-c:a", "libmp3lame", "-b:a", "64k", str(prepared)])
        prepared.replace(audio)
    record["files"] = [name for name in files if not name.endswith(".mp3")] + [audio.name]
    record["carousel_audio_sources"] = offsets
    record["transcribed"] = False
    record["described"] = False  # the old note remains until a refreshed one is ready
    record.pop("transcribed_by", None)
    return True


def best(versions: list) -> str | None:
    """Largest version's URL, or None when Instagram lists no versions (seen on ad carousels)."""
    versions = [v for v in versions or [] if v.get("url")]
    if not versions:
        return None
    return max(versions, key=lambda v: v.get("width", 0) * v.get("height", 0))["url"]


def save_url(url: str, path: Path) -> None:
    resp = requests.get(url, headers=HEADERS, timeout=60, stream=True)
    if resp.status_code != 200:
        raise RuntimeError(f"HTTP {resp.status_code} fetching media file")
    tmp = path.with_name(path.name + ".part")
    with open(tmp, "wb") as fh:
        for chunk in resp.iter_content(1 << 16):
            fh.write(chunk)
    tmp.replace(path)


def download_images(media: dict, folder: Path, base: str) -> list:
    """Photo or carousel, straight from the media info. Links expire, so they are fetched now."""
    if media.get("media_type") == 8:
        slides = media.get("carousel_media") or []
        names = [f"{base}_{n}" for n in range(1, len(slides) + 1)]
    else:
        slides, names = [media], [base]
    files = []
    for slide, name in zip(slides, names):
        # A slide can list no versions at all; use the image if the video is missing, skip it if both are.
        video = best(slide.get("video_versions"))
        image = best((slide.get("image_versions2") or {}).get("candidates"))
        if video:
            path = folder / f"{name}.mp4"
            save_url(video, path)
        elif image:
            path = folder / f"{name}.jpg"
            save_url(image, path)
        else:
            continue
        files.append(path.name)
    if not files:
        raise RuntimeError("No image or video links in the post (empty slides)")
    return files


def download_post(record: dict, ig_dir: Path, cookies: dict, firefox_profile: str) -> None:
    folder = post_dir(ig_dir, record)
    folder.mkdir(parents=True, exist_ok=True)
    base = base_name(record)

    if record.get("type") == "Reel":
        try:
            files = download_video(record, folder, base, firefox_profile)
        except Exception as exc:  # noqa: BLE001
            first = str(exc).strip()[:300]
            if classify(first) != "post":
                raise  # the network or the login: the second route would fail the same way
            logger.info(f"  yt-dlp failed ({first[:120]}), trying the app API")
            try:
                files = download_video_from_api(record, folder, base, cookies)
            except Exception as second:  # noqa: BLE001
                raise RuntimeError(f"{str(second).strip()[:300]} | first try, yt-dlp: {first}") from None
    else:
        # /p/ links can be a photo, a carousel or a video; the media info says which.
        # From the app API: since December 2026 the website answers this with an error page, also when logged in.
        info = dm_api_get(cookies, f"/media/{media_id(record['shortcode'])}/info/")
        items = info.get("items") or []
        if not items:
            raise RuntimeError("Post not found (deleted or private)")
        link = media_to_link(items[0])
        record["type"] = link["type"]
        if link["caption"] and not record.get("caption"):
            record["caption"] = link["caption"]
        if items[0].get("media_type") == 2:
            files = download_video(record, folder, base, firefox_profile)
        else:
            files = download_images(items[0], folder, base)

    record["files"] = files
    prepare_carousel_audio(record, folder)
    record["downloaded"] = True
    record["error"] = False


def short_error(exc: Exception) -> str:
    text = str(exc).strip()
    # api_get errors end with the response body; the status line is enough.
    return text.split(": ", 1)[0] if text.startswith("HTTP ") else text[:300]


def save(data: dict, path: Path) -> None:
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False))
    tmp.replace(path)


def main() -> int:
    args = parse_args()
    if args.min_sleep > args.max_sleep:
        raise SystemExit("--min-sleep must be less than or equal to --max-sleep.")
    if args.quiet_hours and not re.fullmatch(r"\d{1,2}-\d{1,2}", args.quiet_hours):
        raise SystemExit("--quiet-hours must look like 23-8, or be empty.")

    data = json.loads(args.json.read_text())
    records = sorted(
        data["links"],
        key=lambda r: datetime.strptime(r["sent_at"], SENT_AT_FORMAT),
        reverse=True,
    )
    if args.shortcode:
        records = [r for r in records if r["shortcode"] in args.shortcode]
    todo = [r for r in records if needs_download(r, args.ig_dir, args.retry_failed)]
    if args.limit is not None:
        todo = todo[:args.limit]
    logger.info(f"{len(todo)} posts to download")

    if args.dry_run:
        for record in todo:
            print(f"{record['sent_at']}  {record['type']:<8}  {base_name(record)}")
        return 0
    if not args.source_cap:  # the cap retry belongs to the chat file's run
        CAP_RETRY_FILE.unlink(missing_ok=True)
    if not todo:
        return 0
    if LOGGED_OUT_FILE.exists():
        logger.error(f"Not downloading: {LOGGED_OUT_FILE} exists. {LOGGED_OUT_FILE.read_text().strip()}")
        return LOGGED_OUT_EXIT
    if until := blocked_until():
        logger.error(f"Not downloading: {BLOCKED_FILE} keeps Instagram requests stopped until {until:%a %b %-d %H:%M}")
        return BLOCKED_EXIT
    daily_cap = cap_for_today(args.daily_cap, datetime.now())
    if daily_cap:
        logger.info(f"Today's cap: {daily_cap} posts in 24 h")

    cookies = load_firefox_cookies(args.firefox_profile)
    logger.info("✓ Firefox cookies loaded")
    args.ig_dir.mkdir(parents=True, exist_ok=True)
    good = known_good(records)  # for check_session, when posts fail
    passes = 0  # failure streaks this run that were not a block

    done = failed = 0
    code = 0
    streak = []  # posts that failed in a row, with no success between them
    for index, record in enumerate(todo, start=1):
        if in_quiet_hours(args.quiet_hours, datetime.now()):
            logger.info(f"Quiet hours ({args.quiet_hours}), stopping; the rest waits for the next run")
            break
        if args.source_cap and len(recent_attempts(args.source_attempts)) >= args.source_cap:
            logger.info(f"This list's own cap reached ({args.source_cap} posts in 24 h), the rest waits")
            break
        if daily_cap and len(recent_attempts()) >= daily_cap:
            left = len(todo) - index + 1  # posts of this batch still waiting
            next_slot = datetime.fromtimestamp(cap_reopens(recent_attempts(), daily_cap, left)).astimezone()
            retry_at = save_cap_retry(next_slot, args.quiet_hours)
            logger.info(f"Daily cap reached ({daily_cap} posts in 24 h), room for the next {left} at {next_slot:%a %H:%M}")
            if retry_at != next_slot:
                logger.info(f"Quiet hours apply, retry scheduled for {retry_at:%a %H:%M}")
            break
        if index > 1:
            time.sleep(random.uniform(args.min_sleep, args.max_sleep))
        logger.info(f"[{index}/{len(todo)}] {record['type']} {record['shortcode']}")
        note_attempt()
        if args.source_cap:
            note_attempt(args.source_attempts)
        try:
            download_post(record, args.ig_dir, cookies, args.firefox_profile)
            done += 1
            streak = []
            logger.info(f"  ✓ {len(record['files'])} files in {post_dir(args.ig_dir, record)}")
        except Exception as exc:  # noqa: BLE001
            error = short_error(exc)
            kind = classify(str(exc)[:600])  # with Instagram's own words, which short_error cuts off
            folder = post_dir(args.ig_dir, record)
            if folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()  # a failed download leaves no empty folder behind
            if kind == "network":
                # The post was never really tried, so it gets no error and the next run tries it again. Posts that
                # failed just before the outage most likely failed because of it too, so they stop counting.
                logger.warning(f"  ✗ network: {error}")
                for bad in streak:
                    bad["error"] = False
                failed -= len(streak)
                streak = []
                if not wait_for_network(NETWORK_WAIT):
                    logger.error(f"No network for {NETWORK_WAIT // 60} min, stopping")
                    code = 1
                    break
                continue
            if kind == "login":
                state, detail = check_session(cookies, good)
                if state in STOP_TEXT:
                    logger.error(f"  ✗ {error}")
                    logger.error(f"{STOP_TEXT[state][0]} ({detail}). Stopping, wrote {LOGGED_OUT_FILE}")
                    mark_logged_out(detail, state)
                    code = LOGGED_OUT_EXIT
                    break
            failed += 1
            record["downloaded"] = False
            record["error"] = error
            logger.warning(f"  ✗ {error}")
            streak.append(record)
            if args.max_fail_streak and len(streak) >= args.max_fail_streak:
                # Posts rarely break one after another. Before calling it a block, try properly: is the Pi online,
                # and does Instagram still hand out a post that downloaded before?
                online = network_up()
                state, detail = check_session(cookies, good) if online else ("network", "the Pi is offline")
                action = after_streak(online, state, passes)
                if action == "carry_on":
                    passes += 1
                    logger.warning(f"{len(streak)} posts in a row failed, but Instagram answers normally ({detail}): "
                                   "they failed on their own, not a block")
                    streak = []
                    continue
                # The posts are most likely fine: clear their errors so they are tried again later.
                for bad in streak:
                    bad["error"] = False
                failed -= len(streak)
                if action == "stop":
                    logger.error(f"{STOP_TEXT[state][0]} ({detail}). Stopping, wrote {LOGGED_OUT_FILE}")
                    mark_logged_out(detail, state)
                    code = LOGGED_OUT_EXIT
                    break
                if action == "network":
                    # The Wi-Fi dropped (2026-10-27 and 2026-10-30 this paused the pipeline for a day with no
                    # block at all): these were network failures, so they do not count. Wait, then carry on.
                    logger.warning(f"{len(streak)} posts in a row failed, but the Pi is offline: not a block")
                    streak = []
                    if not wait_for_network(NETWORK_WAIT):
                        logger.error(f"No network for {NETWORK_WAIT // 60} min, stopping")
                        code = 1
                        break
                    continue
                reason = (f"{len(streak)} posts in a row failed, the last with: {error[:200]}. Checked first: the Pi "
                          f"is online, and Instagram's answer for a post that downloaded before was: {detail}")
                until = mark_blocked(reason, args.block_hours)
                logger.error(f"Instagram is most likely blocking the account ({reason}). "
                             f"Stopping until {until:%a %b %-d %H:%M}, wrote {BLOCKED_FILE}")
                code = BLOCKED_EXIT
                break
        finally:
            save(data, args.json)

    logger.info(f"Done. Downloaded: {done} | Failed: {failed} | Tried in the last 24 h: {len(recent_attempts())}")
    return code or (0 if failed == 0 else 1)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        logger.info("Interrupted; posts finished so far are saved")
        sys.exit(130)
