#!/usr/bin/env python3
"""Run download, transcribe and describe in batches until every post is done.

Each batch takes the newest N posts that still need a stage through all three stages, so
finished posts appear early and hailo-ollama is back between batches. The scripts run one
after another, never at the same time, because they all write the export file.

After describe, each batch also upgrades up to --upgrade-batch posts that Qwen described to
Claude (describe.py --upgrade). Upgrades pause while Claude is at its usage limit, and start again
once a later describe step gets through Claude without hitting it.

At the end of every run, dead_ends.py syncs output/dead_ends.json: posts a stage or research could not
finish, in two lists (comment to get it, and other). See dead_ends.py.

After the batches, each run also researches up to --research-batch described posts (research.py:
the real tool or link behind each post, written as a Research section in its note). Research makes no
Instagram requests, so it runs on rest days and during a block too. It is skipped while Claude is at its
usage limit, and research.py's own lock keeps it from overlapping a research run started by hand.

Each batch starts with export_chat_links.py, so posts shared in the chat since the last run are
picked up (newest first, so they go into that batch). It reads every new message, then at most
--backfill-pages pages of older history, so the rest of the chat comes in a slice per batch.
A failed export is logged as a warning; the batch carries on with the posts already in the file.

While output/LOGGED_OUT or output/BLOCKED stops the Pi's own downloads, each run fetches up to --phone-batch
posts through the Instagram app on the Android phone instead (phone_download.py), then transcribes and describes.

Stop cleanly after the current batch by creating output/STOP (it is removed on exit).
output/PAUSED keeps scheduled and manual runs stopped until it is removed.

Stops that need attention go to the Hermes chat as alerts: a logout, a block cooldown, a crash, and a
last run that never finished. Each is sent once, and again every ALERT_REPEAT_HOURS while it lasts. The
first normal batch afterwards sends one "running again" message. A pause or STOP file sends nothing.

By default it starts itself in the background and returns: it refuses to start if another
run_pipeline.py is running, checks that the export file is valid JSON, moves the last run's
output/pipeline.log to pipeline-<date>-part<N>.log, and notes in the new log when the last run
ended without its finish line (a power cut or a kill). --foreground runs it in this terminal
instead, with no log file.
"""

import argparse
import fcntl
import json
import logging
import os
import random
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from describe import CLAUDE_LIMIT_EXIT, needs_description, written_by_hailo
from download import (SAVES_DAILY, SAVES_JSON, BLOCKED_EXIT, BLOCKED_FILE, CAP_RETRY_FILE, DEFAULT_JSON, IG_DIR, LOGGED_OUT_EXIT,
                      LOGGED_OUT_FILE, blocked_until, last_recheck, needs_download, recheck_logged_out)
from phone_download import STOP_EXIT as PHONE_STOP_EXIT, phone_stop
from research import CLAUDE_LIMIT_EXIT as RESEARCH_LIMIT_EXIT, existing_research, post_notes
from transcribe import needs_transcript

logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    level=logging.INFO,
)
logger = logging.getLogger("ig_pipeline")

HERE = Path(__file__).resolve().parent
STOP_FILE = HERE / "output" / "STOP"
PAUSED_FILE = HERE / "output" / "PAUSED"
LOG_FILE = HERE / "output" / "pipeline.log"
LOCK_FILE = HERE / "output" / "pipeline.lock"
HEALTH_FILE = HERE / "output" / "pipeline_health.json"
FINISH_LINE = "Pipeline ran"
BATCH_LINE = "=== Batch"
ALERT_PREFIX = "[IG saves]"
PHONE_BUSY_EXIT = 3  # phone_lock.py's exit code when another script or a person is on the phone
ALERT_REPEAT_HOURS = 24  # a stop that is still in place is reported again after this long


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--batch", type=int, default=100, help="Posts per stage per batch. Default: 100")
    parser.add_argument("--max-batches", type=int, default=None, help="Stop after this many batches.")
    parser.add_argument(
        "--upgrade-batch",
        type=int,
        default=20,
        help="Qwen posts to upgrade to Claude per batch, after describe. 0 turns upgrades off. Default: 20",
    )
    parser.add_argument(
        "--backfill-pages",
        type=int,
        default=50,
        help="Pages of older chat history (50 messages each) to read per batch. Default: 50",
    )
    parser.add_argument("--no-export", action="store_true", help="Do not run the exporter at the start of each batch.")
    parser.add_argument(
        "--export-every",
        type=float,
        default=6.0,
        help="Read the chat only when the last export is at least this many hours old. 0 reads it every batch. Default: 6",
    )
    parser.add_argument(
        "--rest",
        action="store_true",
        help="Skip some runs on purpose, so the account does not hit Instagram on a fixed schedule: about 1 day in 7 "
        "is a rest day and about 1 run in 4 is skipped. The timer passes it; runs by hand usually leave it off.",
    )
    parser.add_argument(
        "--research-batch",
        type=int,
        default=5,
        help="Described posts to research (research.py) once per run, after the batches. It makes no Instagram "
        "requests, so it also runs on rest days and during a block. 0 turns it off. Default: 5",
    )
    parser.add_argument(
        "--retry-batch",
        type=int,
        default=2,
        help="Dead ends to research again (dead_ends.py) once per run, after research: due retries and deeper "
        "second looks. It makes no Instagram requests. 0 turns it off. Default: 2",
    )
    parser.add_argument(
        "--phone-batch",
        type=int,
        default=3,
        help="Posts to fetch through the phone (phone_download.py) per run while the Pi is logged out or blocked. "
        "It has its own cap of 10 a day. 0 turns it off. Default: 3",
    )
    parser.add_argument(
        "--foreground", action="store_true", help="Run in this terminal instead of starting in the background."
    )
    return parser.parse_args()


REST_DAY_CHANCE = 0.15
SKIP_RUN_CHANCE = 0.25


def rest_reason(now: datetime) -> str | None:
    """Why this run should leave Instagram alone, or None. A rest day stays the same all day."""
    if random.Random(f"rest-{now:%Y-%m-%d}").random() < REST_DAY_CHANCE:
        return f"{now:%a %b %-d} is a rest day"
    if random.random() < SKIP_RUN_CHANCE:
        return "this run was picked at random to be skipped"
    return None


SAVES_SYNC = SAVES_JSON.parent / "sync_saves.py"
SAVES_SYNC_EVERY = 20  # hours between reads of the saved list (about 10 requests; a full read once a week)


def source_files() -> list:
    """The export files the stages run on. Saves go first, so their 10 a day are not crowded out by the chat backlog."""
    return ([SAVES_JSON] if SAVES_JSON.exists() else []) + [DEFAULT_JSON]


def source_args(source: Path, script: str = "") -> tuple:
    """Extra stage arguments for an export file: none for the chat file."""
    if source == DEFAULT_JSON:
        return ()
    return ("--json", str(source)) + (("--source-cap", str(SAVES_DAILY)) if script == "download.py" else ())


def sync_saves() -> None:
    """Read the saved list about once a day. A failure is only logged; the saves file keeps what it had."""
    if not SAVES_SYNC.exists():
        return
    try:
        synced = datetime.fromisoformat(json.loads(SAVES_JSON.read_text())["synced_at"])
        age = (datetime.now(timezone.utc) - synced).total_seconds() / 3600
    except (OSError, ValueError, KeyError, TypeError):
        age = float("inf")
    if age < SAVES_SYNC_EVERY:
        logger.info(f"  Saved list read {age:.1f} h ago, next read after {SAVES_SYNC_EVERY} h")
        return
    started = time.monotonic()
    try:
        result = subprocess.run([sys.executable, str(SAVES_SYNC)], cwd=SAVES_SYNC.parent,
                                env={**os.environ, "IG_PIPELINE": "1"})
        logger.info(f"  sync_saves.py finished in {(time.monotonic() - started) / 60:.1f} min (exit code {result.returncode})")
        if result.returncode:
            logger.warning(f"  SAVES SYNC FAILED: no new saved posts this run. See {SAVES_SYNC.parent / 'sync.log'}")
    except OSError:
        logger.exception("Could not start the saves sync")


def pending(source: Path = None) -> dict:
    """What is left to do, in one export file or (with no file given) in all of them."""
    links = []
    for path in ([source] if source else source_files()):
        try:
            links += json.loads(path.read_text())["links"]
        except (OSError, ValueError, KeyError):
            if path == DEFAULT_JSON:
                raise
            logger.warning(f"  Could not read {path.name}; saved posts are skipped this time")
    return {
        "download": sum(needs_download(r, IG_DIR, False) for r in links),
        "transcribe": sum(needs_transcript(r, IG_DIR, False) for r in links),
        "describe": sum(bool(needs_description(r, False, False)) for r in links),
        "qwen": sum(written_by_hailo(r) for r in links),
        "errors": sum(bool(r.get("error")) for r in links),
    }


def research_pending() -> int:
    """Described posts whose note has no Research section yet."""
    return sum(not existing_research(n.read_text(encoding="utf-8")) for n in post_notes(IG_DIR))


def research(batch: int, claude_limited: bool) -> None:
    """Research up to batch described posts. Skipped while Claude is at its usage limit."""
    left = research_pending()
    if not left:
        return
    if claude_limited:
        logger.info(f"  Research skipped this run: Claude is at its usage limit ({left} posts waiting)")
        return
    logger.info(f"Research: {left} posts waiting, up to {batch} this run")
    if run_stage("research.py", batch) == RESEARCH_LIMIT_EXIT:
        logger.info("  Research stopped: Claude is at its usage limit")


def dead_end_retries(batch: int, claude_limited: bool) -> None:
    """Research up to batch dead ends again (dead_ends.py: retries and second looks). No Instagram requests."""
    import dead_ends

    waiting = len(dead_ends.due(dead_ends.load()))
    if not waiting:
        return
    if claude_limited:
        logger.info(f"  Dead end retries skipped this run: Claude is at its usage limit ({waiting} due)")
        return
    logger.info(f"Dead end retries: {waiting} due, up to {batch} this run")
    os.environ["IG_PIPELINE"] = "1"  # research.py's output is already in the pipeline log
    counts = dead_ends.retry_due(batch, log=logger.info)
    logger.info(f"  Dead end retries finished: {counts}")


def phone_fallback(args: argparse.Namespace) -> bool:
    """Fetch a few chat posts through the phone while the Pi's own session is stopped, then finish them.

    Returns True when Claude hit its usage limit during describe.
    """
    if args.rest and (reason := rest_reason(datetime.now())):
        logger.info(f"  Phone downloads rest too: {reason}")
        return False
    if reason := phone_stop():
        logger.error(f"  Phone downloads are stopped: {reason}")
    elif pending(DEFAULT_JSON)["download"]:
        logger.info(f"The Pi's Instagram session is stopped: up to {args.phone_batch} posts through the phone")
        code = run_stage("phone_download.py", args.phone_batch)
        if code == PHONE_BUSY_EXIT:
            logger.info("  The phone is busy (another script, or in use); the next run tries again")
        elif code == PHONE_STOP_EXIT:
            logger.error(f"  PHONE STOPPED: {phone_stop()}")
    limited = False
    for script, key in (("transcribe.py", "transcribe"), ("describe.py", "describe")):
        if pending(DEFAULT_JSON)[key] and run_stage(script, args.batch) == CLAUDE_LIMIT_EXIT and key == "describe":
            limited = True
    return limited


def pi_status() -> str:
    """Temperature and throttle flags, so a crash or slowdown can be matched to the heat."""
    try:
        temp = subprocess.run(["vcgencmd", "measure_temp"], capture_output=True, text=True).stdout.strip()
        throttled = subprocess.run(["vcgencmd", "get_throttled"], capture_output=True, text=True).stdout.strip()
        return f"{temp}, {throttled}"
    except OSError:
        return "vcgencmd not available"


def other_runner() -> int | None:
    """PID of another run_pipeline.py, if one is running."""
    skip = {os.getpid(), os.getppid()}
    for proc in Path("/proc").iterdir():
        if not proc.name.isdigit() or int(proc.name) in skip:
            continue
        try:
            cmdline = (proc / "cmdline").read_bytes().split(b"\0")
        except OSError:
            continue
        # Only Python running the script counts, not an editor or tail with the file open.
        if Path(cmdline[0].decode(errors="replace")).name.startswith("python") and any(
            arg.endswith(b"run_pipeline.py") for arg in cmdline
        ):
            return int(proc.name)
    return None


def archive_log() -> tuple[Path, bool] | None:
    """Move the last run's log to pipeline-<date>-part<N>.log; also say whether it ended with its finish line.

    A log from today whose run finished stays in place, and the next run appends to it.
    """
    if not LOG_FILE.exists() or LOG_FILE.stat().st_size == 0:
        return None
    # A Ctrl+C or a traceback can follow the finish line, so look for it anywhere in the log.
    # A log holding only describe.py runs by hand never had a pipeline run to finish.
    text = LOG_FILE.read_text(errors="replace")
    finished = FINISH_LINE in text or BATCH_LINE not in text
    day = time.strftime("%Y-%m-%d", time.localtime(LOG_FILE.stat().st_mtime))
    # The timer starts a short run every 2 hours; finished runs from today share one log instead of a file each.
    if finished and day == time.strftime("%Y-%m-%d"):
        return None
    part = 1
    while (dest := LOG_FILE.with_name(f"pipeline-{day}-part{part}.log")).exists():
        part += 1
    LOG_FILE.rename(dest)
    return dest, finished


def start_background(argv: list[str]) -> int:
    """Check, archive the old log, then start the runner detached with its output in output/pipeline.log."""
    if pid := other_runner():
        logger.error(f"run_pipeline.py is already running (PID {pid}). Stop it first: touch {STOP_FILE}")
        return 1
    try:
        json.loads(DEFAULT_JSON.read_text())
    except (OSError, ValueError) as e:
        logger.error(f"{DEFAULT_JSON} is not readable JSON, not starting: {e}")
        return 1
    archived = archive_log()
    with LOG_FILE.open("a") as log:
        file_log = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_log.setFormatter(logging.getLogger().handlers[0].formatter)
        logger.addHandler(file_log)
        if archived:
            dest, finished = archived
            logger.info(f"Last run's log moved to {dest.name}")
            if not finished:
                logger.warning(f"The last run ended without its finish line (power cut or killed?), see {dest.name}")
                alert(f"unfinished:{dest.name}", "The last run ended without finishing (power cut or killed?). "
                      f"Started again now. Old log: output/{dest.name}")
        logger.info(f"Starting: {pi_status()}")
        logger.removeHandler(file_log)
        file_log.close()
        child = subprocess.Popen(
            [sys.executable, str(Path(__file__).resolve()), *argv, "--foreground"],
            cwd=HERE,
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=subprocess.STDOUT,
            start_new_session=True,
        )
    logger.info(f"Pipeline started in the background (PID {child.pid})")
    logger.info(f"Follow it: tail -f {LOG_FILE}")
    logger.info(f"Stop after the current batch: touch {STOP_FILE}")
    return 0


def run_stage(script: str, batch: int, *extra: str) -> int:
    """Run one stage; a failed post is recorded in the export file, so a non zero exit is only logged."""
    started = time.monotonic()
    # IG_PIPELINE tells describe.py its output is already in the pipeline log, also with --foreground.
    result = subprocess.run(
        [sys.executable, str(HERE / script), "--limit", str(batch), *extra],
        cwd=HERE,
        env={**os.environ, "IG_PIPELINE": "1"},
    )
    name = " ".join((script,) + extra)
    logger.info(f"  {name} finished in {(time.monotonic() - started) / 60:.1f} min (exit code {result.returncode})")
    return result.returncode


def hours_since_export() -> float:
    """Hours since the export file's `exported_at`; very large when it is missing or unreadable."""
    try:
        exported = datetime.fromisoformat(json.loads(DEFAULT_JSON.read_text())["exported_at"])
        return (datetime.now(timezone.utc) - exported).total_seconds() / 3600
    except (OSError, ValueError, KeyError, TypeError):
        return float("inf")


def export(backfill_pages: int) -> bool:
    """Pick up new posts from the chat; a failure is only logged, the batch goes on without them."""
    started = time.monotonic()
    attempted_at = datetime.now().astimezone().isoformat(timespec="seconds")
    state = load_health_state()
    state["last_chat_sync_attempt"] = attempted_at
    try:
        result = subprocess.run(
            [sys.executable, str(HERE / "export_chat_links.py"), "--backfill-pages", str(backfill_pages)], cwd=HERE
        )
        success = result.returncode == 0
        state["last_chat_sync_result"] = "success" if success else "failed"
        state["last_chat_sync_error"] = None if success else f"export_chat_links.py exited with code {result.returncode}"
        if success:
            state["last_chat_sync_success"] = datetime.now().astimezone().isoformat(timespec="seconds")
    except OSError as e:
        success = False
        state["last_chat_sync_result"] = "failed"
        state["last_chat_sync_error"] = str(e)
        logger.exception("Could not start chat exporter")
    save_health_state(state)
    if 'result' in locals():
        logger.info(f"  export_chat_links.py finished in {(time.monotonic() - started) / 60:.1f} min (exit code {result.returncode})")
    else:
        logger.info(f"  export_chat_links.py could not start after {(time.monotonic() - started) / 60:.1f} min")
    if not success:
        logger.warning("  EXPORT FAILED: no new posts from the chat this batch. The error is just above.")
    return success


def load_health_state() -> dict:
    try:
        return json.loads(HEALTH_FILE.read_text())
    except (OSError, ValueError):
        return {}


def save_health_state(state: dict) -> None:
    HEALTH_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = HEALTH_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, indent=2) + "\n")
    tmp.replace(HEALTH_FILE)


def alert(key: str, text: str) -> None:
    """Report a stop or failure to the Hermes chat, once per key and again daily while it lasts."""
    from status_report import HERMES_ALERT_TARGET, send_hermes

    state = load_health_state()
    last = state.get("last_alert") or {}
    if last.get("key") == key and not last.get("resolved"):
        try:
            if datetime.now(timezone.utc) - datetime.fromisoformat(last["at"]) < timedelta(hours=ALERT_REPEAT_HOURS):
                return
        except (KeyError, ValueError, TypeError):
            pass
    sent, error = send_hermes(f"{ALERT_PREFIX} {text}", target=HERMES_ALERT_TARGET)
    if not sent:
        logger.error(f"Could not send the alert to Hermes: {error}")
        return
    logger.info(f"Alert sent to Hermes: {text}")
    state = load_health_state()
    state["last_alert"] = {"key": key, "at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "text": text}
    save_health_state(state)


def resolve_alert() -> None:
    """After an alert, say once that the pipeline finished a batch normally again."""
    from status_report import HERMES_ALERT_TARGET, send_hermes

    state = load_health_state()
    last = state.get("last_alert")
    if not last or last.get("resolved"):
        return
    sent, error = send_hermes(f"{ALERT_PREFIX} Running again: a batch finished normally.",
                              target=HERMES_ALERT_TARGET)
    if not sent:
        logger.error(f"Could not send the running again message to Hermes: {error}")
        return
    last["resolved"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    save_health_state(state)


def stop_alert() -> tuple[str, str] | None:
    """Key and text of the alert for an Instagram stop that is in place now, or None."""
    reason = phone_stop()
    phone_key = f":phone:{reason}" if reason else ""
    phone = (f" The phone is stopped too: {reason}." if reason
             else " Meanwhile the phone fetches up to 10 posts a day.")
    if LOGGED_OUT_FILE.exists():
        lines = LOGGED_OUT_FILE.read_text(errors="replace").strip().splitlines()
        reason = lines[0] if lines else "no reason recorded"
        action = lines[1] if len(lines) > 1 else "Log in to instagram.com in Firefox on the Pi."
        checked, result = last_recheck()
        again = f" Tested again {checked:%a %b %-d %-I:%M %p}: {result}." if checked else ""
        return (f"logged_out:{reason}{phone_key}",
                f"Stopped, and it needs you: {reason}. The Pi downloads nothing until then. {action}{again}{phone}")
    if until := blocked_until():
        try:
            tried = str(json.loads(BLOCKED_FILE.read_text()).get("reason") or "")
        except (OSError, ValueError, AttributeError):
            tried = ""
        return (f"blocked:{until.isoformat()}{phone_key}",
                f"Paused, nothing for you to do: Instagram is probably refusing the account. No Instagram requests "
                f"from the Pi until {until:%a %b %-d %-I:%M %p}; it starts again by itself after that."
                f"{' What happened: ' + tried[:500] if tried else ''}{phone}")
    return None


def next_regular_timer_start(now: datetime | None = None) -> datetime:
    """Next nominal run from ig-pipeline.timer, which adds up to 20 minutes of jitter."""
    now = now or datetime.now().astimezone()
    candidates = []
    for day_offset in (0, 1):
        day = (now + timedelta(days=day_offset)).date()
        candidates.extend(
            datetime.combine(day, datetime.min.time(), tzinfo=now.tzinfo).replace(hour=hour)
            for hour in range(8, 23, 2)
        )
    return next(candidate for candidate in candidates if candidate > now)


def cancel_cap_retry() -> None:
    """Cancel a previously scheduled one-shot retry, if any."""
    try:
        subprocess.run(
            ["systemctl", "--user", "stop", "ig-pipeline-cap-retry.timer"],
            capture_output=True, text=True, timeout=15,
        )
    except (OSError, subprocess.TimeoutExpired):
        pass


def schedule_cap_retry() -> None:
    """Add a one-shot user timer when a cap slot opens before the next regular run."""
    if PAUSED_FILE.exists():
        cancel_cap_retry()
        return
    if not CAP_RETRY_FILE.exists():
        cancel_cap_retry()
        return
    try:
        retry = datetime.fromisoformat(json.loads(CAP_RETRY_FILE.read_text())["next_attempt_at"])
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"Could not read the download cap retry time: {e}")
        return
    now = datetime.now().astimezone()
    if retry.tzinfo is None:
        retry = retry.astimezone()
    if retry <= now or LOGGED_OUT_FILE.exists() or BLOCKED_FILE.exists():
        CAP_RETRY_FILE.unlink(missing_ok=True)
        cancel_cap_retry()
        return
    # A normal run will try first if it starts in the same timer window, or before the cap reopens.
    if retry >= next_regular_timer_start(now):
        cancel_cap_retry()
        logger.info(f"Periodic timer will check downloads before the cap slot reopens at {retry:%a %H:%M}")
        return

    cancel_cap_retry()
    calendar_time = retry.strftime("%Y-%m-%d %H:%M:%S")
    wait_for_pipeline = (
        "while systemctl --user is-active --quiet ig-pipeline.service; do sleep 15; done; "
        "exec systemctl --user start ig-pipeline.service"
    )
    try:
        result = subprocess.run(
            [
                "systemd-run", "--user", "--quiet", "--collect", "--unit=ig-pipeline-cap-retry",
                f"--on-calendar={calendar_time}", "--timer-property=AccuracySec=1s",
                "--timer-property=RandomizedDelaySec=0", "/bin/bash", "-lc", wait_for_pipeline,
            ],
            capture_output=True, text=True, timeout=20,
        )
    except (OSError, subprocess.TimeoutExpired) as e:
        logger.warning(f"Could not schedule the download cap retry; the regular timer remains active: {e}")
        return
    if result.returncode == 0:
        logger.info(f"Scheduled a download cap retry for {retry:%a %b %d %H:%M}")
    else:
        detail = (result.stderr or result.stdout).strip()
        logger.warning(f"Could not schedule the download cap retry; the regular timer remains active: {detail}")


def main() -> int:
    args = parse_args()
    if PAUSED_FILE.exists():
        logger.info(f"Instagram pipeline is paused: {PAUSED_FILE}")
        return 0
    if not args.foreground:
        return start_background(sys.argv[1:])
    if pid := other_runner():
        logger.error(f"run_pipeline.py is already running (PID {pid})")
        return 1
    # Also protects against maintenance jobs in a different process namespace.
    lock = LOCK_FILE.open("a")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        lock.close()
        logger.info("Pipeline state is locked by another run or maintenance job; waiting for the next scheduled run")
        return 0
    STOP_FILE.unlink(missing_ok=True)
    run_started = time.monotonic()
    batch_no = 0
    # Qwen posts count as work left only while upgrades are on.
    work = ("download", "transcribe", "describe") + (("qwen",) if args.upgrade_batch else ())
    crash = None
    claude_limited = False
    try:
        # A stop that needs a person is tested again by itself, so a new login is noticed without deleting a file.
        if recheck_logged_out():
            logger.info("The Instagram session works again: output/LOGGED_OUT removed, downloads start again")
    except Exception:
        logger.exception("Could not test the stopped Instagram session again")
    # Only a stop from an earlier run: right after a logout or block the account gets a break until the next run.
    use_phone = args.phone_batch > 0 and (LOGGED_OUT_FILE.exists() or blocked_until() is not None)
    try:
        while True:
            if PAUSED_FILE.exists():
                logger.info("Pause file found, stopping")
                break
            if args.max_batches and batch_no >= args.max_batches:
                logger.info(f"Stopping after {batch_no} batches (--max-batches)")
                break
            if STOP_FILE.exists():
                logger.info("Stop file found, stopping")
                break
            # Every request to Instagram waits while the session is logged out.
            if LOGGED_OUT_FILE.exists():
                logger.error(f"Instagram needs you, no requests from the Pi: {LOGGED_OUT_FILE.read_text().strip()}")
                break
            if until := blocked_until():
                logger.error(f"Instagram cooldown until {until:%a %b %-d %H:%M}, stopping: see {BLOCKED_FILE}")
                break
            if args.rest and batch_no == 0 and (reason := rest_reason(datetime.now())):
                logger.info(f"Resting, no Instagram requests: {reason}")
                break
            # Export first, so a restart with an empty backlog still picks up new posts. Reading the chat every
            # batch looked like a bot, so it waits --export-every hours between reads.
            if not args.no_export:
                age = hours_since_export()
                if age >= args.export_every:
                    export(args.backfill_pages)
                else:
                    logger.info(f"  Chat read {age:.1f} h ago, next read after {args.export_every:g} h")
                sync_saves()
            before = pending()
            logger.info(f"Pending: {before}")
            if not any(before[k] for k in work):
                logger.info("Nothing left to do")
                break
            batch_no += 1
            logger.info(f"{BATCH_LINE} {batch_no} === ({pi_status()})")
            describe_hit_limit = False
            stages = (("download.py", "download"), ("transcribe.py", "transcribe"), ("describe.py", "describe"))
            for source, (script, key) in ((s, st) for s in source_files() for st in stages):
                if pending(source)[key]:
                    code = run_stage(script, args.batch, *source_args(source, script))
                    if script == "download.py" and code == LOGGED_OUT_EXIT:
                        logger.error(f"  STOPPED, NEEDS YOU: {LOGGED_OUT_FILE.read_text(errors='replace').strip()}")
                    if script == "download.py" and code == BLOCKED_EXIT:
                        logger.error(f"  BLOCKED: posts kept failing, Instagram requests stop for a while, see {BLOCKED_FILE}")
                    if script == "describe.py" and code == CLAUDE_LIMIT_EXIT:
                        describe_hit_limit = claude_limited = True
                        logger.info("  Claude hit its usage limit during describe, the Hailo did the rest")
            # Each batch tries again, so upgrades start again on their own once the limit resets.
            for source in source_files() if args.upgrade_batch else ():
                if not pending(source)["qwen"]:
                    continue
                if describe_hit_limit:
                    logger.info("  Upgrade skipped this batch: Claude is at its usage limit")
                    break
                if run_stage("describe.py", args.upgrade_batch, "--upgrade", *source_args(source)) == CLAUDE_LIMIT_EXIT:
                    logger.info("  Upgrade stopped: Claude is at its usage limit")
                    break
            after = pending()
            if all(after[k] >= before[k] for k in work):
                logger.warning(f"Batch {batch_no} made no progress, stopping: {after}")
                break
        if use_phone and not PAUSED_FILE.exists() and not STOP_FILE.exists():
            try:
                claude_limited = phone_fallback(args) or claude_limited
            except Exception:
                logger.exception("The phone downloads failed; the rest of the run continues")
        # After the Instagram work, whatever stopped it (rest, block, logout, nothing left).
        if args.research_batch and not PAUSED_FILE.exists() and not STOP_FILE.exists():
            research(args.research_batch, claude_limited)
        if args.retry_batch and not PAUSED_FILE.exists() and not STOP_FILE.exists():
            try:
                dead_end_retries(args.retry_batch, claude_limited)
            except Exception:
                logger.exception("Dead end retries failed; the rest of the run continues")
    except Exception as e:
        crash = e
        raise
    finally:
        STOP_FILE.unlink(missing_ok=True)
        logger.info(f"{FINISH_LINE} {batch_no} batches in {(time.monotonic() - run_started) / 3600:.1f} h")
        try:
            if crash is not None:
                alert(f"crash:{type(crash).__name__}:{crash}",
                      f"Crashed: {type(crash).__name__}: {str(crash)[:300]}. systemd starts it again in 15 "
                      "minutes. Log: output/pipeline.log")
            elif stop := stop_alert():
                alert(*stop)
            elif batch_no:
                resolve_alert()
        except Exception:
            logger.exception("Could not send the Hermes alert")
        try:
            import dead_ends

            changes = dead_ends.sync()
            logger.info(f"Dead ends list synced ({dead_ends.DEAD_ENDS_FILE.name}): {changes}, open {dead_ends.summary()}")
        except Exception:
            logger.exception("Could not sync the dead ends list")
        try:
            # Free (no network, no Claude), so the account index never goes out of date.
            result = subprocess.run([sys.executable, str(HERE / "accounts.py")], cwd=HERE, capture_output=True,
                                    text=True, timeout=300)
            logger.info(f"Account index rebuilt: {(result.stdout or result.stderr).strip()[:200]}")
        except Exception:
            logger.exception("Could not rebuild the account index")
        try:
            from status_report import post_daily_status, write_daily_status

            schedule_cap_retry()
            report_path, snapshot = write_daily_status()
            logger.info(f"Daily status snapshot appended to {report_path}")
            health = load_health_state()
            if (stop_alert() and health.get("last_status_post_result") == "sent"
                    and health.get("last_status_post_date") == datetime.now().astimezone().strftime("%Y-%m-%d")):
                # Stopped (logged out or blocked): every snapshot is the same, so post only the first one each day.
                logger.info("Stopped, and today's status snapshot was already posted: not posting it again")
                posted = None
            else:
                posted = post_daily_status(snapshot)
            if posted is None:
                pass
            elif posted:
                logger.info("This run's status snapshot posted to the configured Hermes chat")
            else:
                logger.error("Could not post this run's status snapshot to Hermes; see the delivery error")
        except Exception:
            logger.exception("Could not update the daily status report")
        lock.close()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        logger.info("Interrupted; posts finished so far are saved")
        sys.exit(130)
