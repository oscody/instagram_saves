#!/usr/bin/env python3
"""Sync the posts saved on Instagram (account djboglemusic) to saves_djboglemusic.json.

This is the saves source for the ig_automation pipeline, next to the chat export (output/iambogle.json).
Plan: vault note `plan - ig saves sync by claude`.

What one run does:

1. Reads the saved list ("All posts") page by page.
2. Reads the list of collections, for their names.
3. Reads a collection's own posts when it holds more posts than the saved list showed for it. The saved
   list leaves some posts out (seen 2026-11-17), so this is how the missing ones are found. To keep the
   daily run small (about 10 requests), a collection is read again only when its post count changed since
   it was last read. Once every FULL_READ_DAYS days, or with --full, every such collection is read again.
4. Writes saves_djboglemusic.json: one record per post, in the same format as output/iambogle.json, plus
   the collection names, the publish date, the day this sync first saw the post, and whether the post is
   already in the chat file (`in_chat`).

Rules:

* Nothing is ever removed. A post that is no longer saved stays, with `still_saved` set to false. That is
  only decided on a full read.
* `sent_at` is when this sync first saw the post. The pipeline names the post's folder from it
  (IG/2026-11-17_2153_<code>), the same way it uses the time a chat post was shared.
* Pipeline status on a record (downloaded, transcribed, described, error, files) is never changed here.
* The file is written only when the saved list was read to the end, so a failed run cannot look complete.
* It asks Instagram through the app API (i.instagram.com), like the chat export. The old web address
  (www.instagram.com/api/v1/feed/saved/posts/) stopped returning data.
* Same safety rules as the pipeline: no run while output/LOGGED_OUT, output/BLOCKED or output/PAUSED
  exists, none in quiet hours, none while the pipeline holds its lock, and a pause between requests.

Run it with the venv in this folder:
  .venv/bin/python sync_saves.py             normal run
  .venv/bin/python sync_saves.py --dry-run   read and report, write nothing but the log
"""
import argparse
import fcntl
import json
import logging
import os
import random
import sys
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUTOMATION = HERE.parent / "ig_automation"
sys.path.insert(0, str(AUTOMATION))

import export_chat_links as ex  # noqa: E402  (login cookies, app API requests, record format)
from download import BLOCKED_FILE, LOGGED_OUT_FILE, blocked_until, in_quiet_hours  # noqa: E402

ACCOUNT = "djboglemusic"
SAVES_JSON = HERE / f"saves_{ACCOUNT}.json"
LOG_FILE = HERE / "sync.log"
CHAT_JSON = AUTOMATION / "output" / "iambogle.json"
PIPELINE_LOCK = AUTOMATION / "output" / "pipeline.lock"
PAUSED_FILE = AUTOMATION / "output" / "PAUSED"
QUIET_HOURS = "23-8"
MIN_WAIT, MAX_WAIT = 5, 9  # seconds between requests
MAX_REQUESTS = 150  # hard stop for one run
FULL_READ_DAYS = 7  # how often every collection with unseen posts is read again
COLLECTION_TYPES = ["ALL_MEDIA_AUTO_COLLECTION", "MEDIA"]

logger = logging.getLogger("ig_sync")
logger.setLevel(logging.INFO)
_file = logging.FileHandler(LOG_FILE, encoding="utf-8")
_file.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s", "%Y-%m-%d %H:%M:%S"))
logger.addHandler(_file)  # the console copy comes from the root logger set up in export_chat_links


class Budget(Exception):
    """Raised when a run would go over MAX_REQUESTS."""


class Reader:
    def __init__(self, cookies: dict, max_requests: int):
        self.cookies = cookies
        self.max_requests = max_requests
        self.requests = 0

    def get(self, path: str, params: dict | None = None) -> dict:
        if self.requests >= self.max_requests:
            raise Budget(f"request limit of {self.max_requests} reached")
        if self.requests:
            time.sleep(random.uniform(MIN_WAIT, MAX_WAIT))
        self.requests += 1
        return ex.dm_api_get(self.cookies, path, params)

    def pages(self, path: str, what: str):
        """Yield every page of a paged list. Stops when Instagram says there is no more."""
        max_id, page = None, 0
        while True:
            page += 1
            params = {"count": 50}
            if max_id:
                params["max_id"] = max_id
            data = self.get(path, params)
            logger.info(f"Fetching {what} page {page}: {len(data.get('items', []))} items")
            yield data
            max_id = data.get("next_max_id")
            if not data.get("more_available") or not max_id:
                return


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Sync Instagram saved posts to saves_djboglemusic.json.")
    parser.add_argument("--dry-run", action="store_true", help="Read and report, but do not write the JSON file.")
    parser.add_argument("--ignore-quiet-hours", action="store_true", help=f"Run inside quiet hours ({QUIET_HOURS}) anyway.")
    parser.add_argument("--no-collections", action="store_true", help="Only read the saved list, not each collection.")
    parser.add_argument("--full", action="store_true", help="Read every collection with unseen posts again, not only the changed ones.")
    parser.add_argument("--max-requests", type=int, default=MAX_REQUESTS, help=f"Most requests in one run. Default: {MAX_REQUESTS}")
    return parser.parse_args()


def stop_reason(args: argparse.Namespace) -> str | None:
    """Why this run must not ask Instagram anything, or None."""
    if LOGGED_OUT_FILE.exists():
        return f"{LOGGED_OUT_FILE.name} exists (Instagram wants a login or a security check)"
    if until := blocked_until():
        return f"{BLOCKED_FILE.name} keeps Instagram requests stopped until {until:%a %b %-d %H:%M}"
    if PAUSED_FILE.exists():
        return f"{PAUSED_FILE.name} exists"
    if not args.ignore_quiet_hours and in_quiet_hours(QUIET_HOURS, datetime.now()):
        return f"quiet hours ({QUIET_HOURS})"
    return None


def media_of(item: dict) -> dict:
    return item.get("media") or item


def to_record(media: dict, found_in: str, today: str) -> dict:
    """A record in the chat file's format, plus the fields only saves have."""
    record = {
        "sent_at": datetime.now().strftime(ex.SENT_AT_FORMAT),  # first seen; the folder name comes from it
        **ex.media_to_link(media),
        "source": "saves",
        "media_id": str(media.get("pk") or ""),
        "product_type": media.get("product_type"),
        "published_at": (
            datetime.fromtimestamp(media["taken_at"]).astimezone().isoformat(timespec="seconds")
            if media.get("taken_at") else None
        ),
        "first_seen": today,
        "found_in": found_in,  # "saved_list", or "collection" when only a collection had it
        "collection_ids": [str(i) for i in media.get("saved_collection_ids") or []],
        "collections": [],
        "still_saved": True,
        "in_chat": False,
    }
    ex.add_missing_status(record)
    return record


def merge(old: dict | None, new: dict) -> dict:
    """Keep what the pipeline and earlier runs recorded; refresh what Instagram reports."""
    if old is None:
        return new
    merged = dict(old)
    for key in ("url", "type", "author", "product_type", "published_at", "media_id", "collection_ids"):
        if new.get(key):
            merged[key] = new[key]
    if new.get("caption") and not old.get("caption"):
        merged["caption"] = new["caption"]
    if old.get("found_in") != "saved_list":
        merged["found_in"] = new["found_in"]
    merged.setdefault("sent_at", new["sent_at"])
    merged["still_saved"] = True
    ex.add_missing_status(merged)
    return merged


def chat_shortcodes() -> set:
    try:
        return {link["shortcode"] for link in json.loads(CHAT_JSON.read_text())["links"]}
    except (OSError, ValueError, KeyError) as exc:
        logger.warning(f"Could not read the chat file for the duplicate check: {exc}")
        return set()


def save(data: dict) -> None:
    tmp = SAVES_JSON.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(SAVES_JSON)


def sync(args: argparse.Namespace, reader: Reader) -> dict:
    today = datetime.now().strftime("%Y-%m-%d")
    existing = json.loads(SAVES_JSON.read_text()) if SAVES_JSON.exists() else {"links": []}
    old = {r["shortcode"]: r for r in existing["links"]}
    try:
        days = (datetime.now().astimezone() - datetime.fromisoformat(existing["last_full_read"])).days
    except (KeyError, ValueError, TypeError):
        days = FULL_READ_DAYS
    full = args.full or days >= FULL_READ_DAYS
    seen: dict[str, dict] = {}
    errors = 0

    # 1. The saved list. This must finish, or nothing is written.
    for data in reader.pages("/feed/saved/posts/", "saved posts"):
        for item in data.get("items", []):
            media = media_of(item)
            if media.get("code"):
                seen[media["code"]] = to_record(media, "saved_list", today)
    in_saved_list = len(seen)
    logger.info(f"Total saved posts fetched: {in_saved_list}")

    # 2. Collection names.
    collections: dict[str, dict] = dict(existing.get("collections") or {})
    all_posts_count, collections_complete = existing.get("all_posts_count"), True
    try:
        listed = []
        for data in reader.pages("/collections/list/", "collections"):
            listed += data.get("items", [])
        for c in listed:
            if c.get("collection_type") == "ALL_MEDIA_AUTO_COLLECTION":
                all_posts_count = c.get("collection_media_count")
            else:
                cid = str(c["collection_id"])
                collections[cid] = {**collections.get(cid, {}),
                                    "name": (c.get("collection_name") or "").strip(), "count": c.get("collection_media_count")}
        logger.info(f"Fetched {len(collections)} collections")
    except (RuntimeError, Budget, ex.requests.RequestException) as exc:
        errors += 1
        collections_complete = False
        logger.error(f"Error fetching collections: {str(exc).splitlines()[0][:200]}")

    # 3. Collections that hold more than the saved list showed. Their own lists find the missing posts.
    shown: dict[str, int] = {}
    for record in seen.values():
        for cid in record["collection_ids"]:
            shown[cid] = shown.get(cid, 0) + 1
    to_read = [cid for cid, c in collections.items() if (c.get("count") or 0) > shown.get(cid, 0)]
    to_read += [cid for cid in shown if cid not in collections]  # on posts, but with no name from the list
    if not full:  # only the collections whose count changed since they were last read
        to_read = [cid for cid in to_read if collections.get(cid, {}).get("count") != collections.get(cid, {}).get("count_at_read")]
    if args.no_collections or not collections_complete:
        to_read = []
        full = False
    logger.info(f"{'Full read' if full else 'Short read'}: {len(to_read)} collections to read")
    for cid in to_read:
        name = collections.get(cid, {}).get("name") or cid
        try:
            got = 0
            for data in reader.pages(f"/feed/collection/{cid}/posts/", f"collection '{name}'"):
                if cid not in collections and data.get("collection_name"):
                    collections[cid] = {"name": data["collection_name"].strip(), "count": None}
                for item in data.get("items", []):
                    media = media_of(item)
                    code = media.get("code")
                    if not code:
                        continue
                    got += 1
                    if code not in seen:
                        seen[code] = to_record(media, "collection", today)
                    if cid not in seen[code]["collection_ids"]:
                        seen[code]["collection_ids"].append(cid)
            collections.setdefault(cid, {"name": cid, "count": None})["readable"] = got
            collections[cid]["count_at_read"] = collections[cid].get("count")
        except Budget as exc:
            errors += 1
            collections_complete = False
            logger.error(f"Stopped reading collections: {exc}")
            break
        except (RuntimeError, ex.requests.RequestException) as exc:
            errors += 1
            collections_complete = False
            logger.error(f"Error reading collection '{name}': {str(exc).splitlines()[0][:200]}")

    # 4. Put it together.
    in_chat = chat_shortcodes()
    new = [code for code in seen if code not in old]
    links = []
    for code, record in seen.items():
        merged = merge(old.get(code), record)
        merged["collections"] = sorted({collections[c]["name"] for c in merged["collection_ids"] if c in collections})
        merged["in_chat"] = code in in_chat
        links.append(merged)
    gone = 0
    for code, record in old.items():
        if code not in seen:
            # Only call a post "no longer saved" when everything was read; otherwise leave it as it was.
            if full and collections_complete and record.get("still_saved"):
                record["still_saved"] = False
                record["unsaved_seen"] = today
                gone += 1
            record["in_chat"] = code in in_chat
            links.append(record)

    result = {
        "account": ACCOUNT,
        "source": "saves",
        "synced_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "all_posts_count": all_posts_count,
        "collections_complete": collections_complete,
        "last_full_read": (datetime.now().astimezone().isoformat(timespec="seconds")
                           if full and collections_complete else existing.get("last_full_read")),
        "link_count": len(links),
        "in_chat_count": sum(r["in_chat"] for r in links),
        "collections": collections,
        "links": links,
    }
    only_collection = sum(r.get("found_in") == "collection" for r in links)
    logger.info(
        f"Saved list: {in_saved_list} | only in a collection: {only_collection} | already in the chat file: "
        f"{result['in_chat_count']} | not in the chat file: {len(links) - result['in_chat_count']} | "
        f"no longer saved: {gone} | Instagram's own count: {all_posts_count} | requests: {reader.requests}")
    logger.info("=" * 60)
    logger.info(f"Sync complete: {len(new)} new | {len(seen) - len(new)} skipped | {len(links)} total | {errors} errors")
    logger.info("=" * 60)
    return result


def main() -> int:
    args = parse_args()
    logger.info("=" * 60)
    logger.info("Instagram saves sync started" + (" (dry run)" if args.dry_run else ""))
    logger.info("=" * 60)
    if reason := stop_reason(args):
        logger.info(f"Not syncing, no Instagram requests: {reason}")
        return 0
    if not os.environ.get("IG_PIPELINE"):  # run_pipeline.py starts this itself and already holds the lock
        lock = open(PIPELINE_LOCK, "a")
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            logger.info("Not syncing, no Instagram requests: the pipeline is running")
            return 0

    cookies = ex.load_firefox_cookies(str(ex.FIREFOX_PROFILE))
    logger.info("✓ Firefox cookies loaded")
    try:
        result = sync(args, Reader(cookies, args.max_requests))
    except (RuntimeError, Budget, ex.requests.RequestException) as exc:
        logger.error(f"Sync failed, nothing written: {str(exc).splitlines()[0][:300]}")
        return 1
    if args.dry_run:
        logger.info(f"Dry run: {SAVES_JSON.name} not written")
    else:
        save(result)
        logger.info(f"✓ Wrote {SAVES_JSON}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        logger.info("Interrupted, nothing written")
        sys.exit(130)
