#!/usr/bin/env python3
"""Tests for how download.py decides that it has to stop, replaying the real stops of autumn 2026. No network.

Run: python -m unittest tests.test_download_stops
"""

import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import download as d  # noqa: E402
import run_pipeline as rp  # noqa: E402

# Instagram's answers, copied from output/pipeline*.log.
CHALLENGE = '{"message":"challenge_required","challenge":{"url":"https://www.instagram.com/challenge/?next=x"},"status":"fail"}'
LOGGED_OUT = '{"message":"Please wait a few minutes before you try again.","require_login":true,"igweb_rollout":true,"status":"fail"}'
LOGGED_OUT_2 = '{"error_title":"You\'ve been logged out","error_body":"Please log back in.","message":"login_required","status":"fail","logout_reason":8}'
GONE = '{"message":"Media not found or unavailable","status":"fail"}'
YTDLP_400 = "ERROR: [Instagram] Deo_-tjNueT: Video info extraction failed: HTTP Error 400: Bad Request (caused by <HTTPError 400: Bad Request>)"
T0 = datetime(2026, 12, 1, 12, 50)


class Answers(unittest.TestCase):
    def test_states(self):
        for status, text, location, want in (
            (200, '{"items":[{"code":"a","caption":{"text":"my login challenge"}}],"status":"ok"}', "", "ok"),
            (400, CHALLENGE, "", "challenge"),            # 2026-11-18
            (401, LOGGED_OUT, "", "login"),               # 2026-12-01
            (403, LOGGED_OUT_2, "", "login"),             # 2026-12-01, the saved list
            (400, GONE, "", "gone"),
            (200, '{"items":[],"status":"ok"}', "", "gone"),
            (429, '{"message":"Please wait a few minutes before you try again.","status":"fail"}', "", "wait"),
            (200, "<!DOCTYPE html><html><head>", "", "unknown"),  # 2026-12-16, the website's error page
            (302, "", "https://www.instagram.com/accounts/login/?next=/api/v1/media/1/info/", "login"),  # 2026-10-16
            (302, "", "https://www.instagram.com/challenge/?next=x", "challenge"),
            (500, '{"message":"oops"}', "", "unknown"),
        ):
            self.assertEqual(d.classify_answer(status, text, location)[0], want, (status, text[:40]))

    def test_gone_twice_is_not_ok(self):
        answer = mock.Mock(status_code=400, text=GONE, is_redirect=False, headers={})
        cookies = {"sessionid": "1%3Aa", "ds_user_id": "1"}
        with mock.patch.object(d.requests, "get", return_value=answer) as get:
            state, _ = d.check_session(cookies, [{"shortcode": "DgX9Z8xksCH"}, {"shortcode": "DfH5xkwMUCC"}])
        self.assertEqual((state, get.call_count), ("unknown", 2))
        self.assertEqual(d.check_session(cookies, [])[0], "unknown")

    def test_what_a_streak_leads_to(self):
        self.assertEqual(d.after_streak(False, "network", 0), "network")   # 2026-10-27: the Wi-Fi dropped
        self.assertEqual(d.after_streak(True, "challenge", 0), "stop")     # 2026-11-18: a security check
        self.assertEqual(d.after_streak(True, "login", 0), "stop")         # 2026-12-01: logged out
        self.assertEqual(d.after_streak(True, "ok", 0), "carry_on")        # two dead posts next to each other
        self.assertEqual(d.after_streak(True, "ok", d.MAX_STREAK_PASSES), "block")
        self.assertEqual(d.after_streak(True, "unknown", 0), "block")      # 2026-10-16
        self.assertEqual(d.after_streak(True, "wait", 0), "block")


class CapSlot(unittest.TestCase):
    """2026-12-18: 37 tries against a cap of 31 gave 5 wake-ups in 4 minutes and a lost run."""

    def test_waits_until_there_is_really_room(self):
        day = 24 * 3600
        tries = [1000 + 60 * n for n in range(37)]
        self.assertEqual(d.cap_reopens(tries, 31), 1000 + 60 * 6 + day)  # 7 tries have to age out
        self.assertEqual(d.cap_reopens(tries[:31], 31), 1000 + day)  # exactly at the cap: the oldest one
        self.assertEqual(d.cap_reopens([5, 3, 9], 2), 5 + day)  # order of the list does not matter

    def test_waits_for_room_for_the_whole_batch(self):
        """2026-12-21: at the cap, a wake-up for each single slot gave 4 extra starts and a false 'failed' message."""
        day = 24 * 3600
        tries = [1000 + 60 * n for n in range(32)]
        self.assertEqual(d.cap_reopens(tries, 32, room=10), 1000 + 60 * 9 + day)  # the 10th oldest has to age out
        self.assertEqual(d.cap_reopens(tries, 32, room=99), 1000 + 60 * 31 + day)  # never later than the newest try
        self.assertEqual(d.cap_reopens(tries + [5000] * 5, 32, room=10), 1000 + 60 * 14 + day)  # over the cap as well


class Recheck(unittest.TestCase):
    def test_when_it_is_due(self):
        hour = timedelta(hours=1)
        self.assertIsNone(d.recheck_due(T0, None, None, T0 + 2 * hour))
        self.assertIsNone(d.recheck_due(T0, None, T0 - hour, T0 + 2 * hour))          # opened before the stop
        self.assertIn("Firefox", d.recheck_due(T0, None, T0 + hour, T0 + 2 * hour))   # 2026-12-10: a new login
        self.assertIn("24 hours", d.recheck_due(T0, None, None, T0 + 25 * hour))
        checked = T0 + 30 * hour
        self.assertIsNone(d.recheck_due(T0, checked, checked + hour, checked + 2 * hour))  # too soon after a test
        self.assertIn("Firefox", d.recheck_due(T0, checked, checked + hour, checked + 4 * hour))
        self.assertIsNone(d.recheck_due(T0, checked, None, checked + 23 * hour))
        self.assertIn("24 hours", d.recheck_due(T0, checked, None, checked + 24 * hour))

    def run_it(self, state, visited_after=1, existing="login"):
        with tempfile.TemporaryDirectory() as temp:
            flag, recheck = Path(temp) / "LOGGED_OUT", Path(temp) / "session_recheck.json"
            with mock.patch.object(d, "LOGGED_OUT_FILE", flag), mock.patch.object(d, "RECHECK_FILE", recheck), \
                    mock.patch.object(d, "load_firefox_cookies", lambda profile: {"sessionid": "1"}), \
                    mock.patch.object(d, "check_session", return_value=(state, "the answer")) as check:
                d.mark_logged_out("HTTP 401", existing)
                stopped = datetime.fromtimestamp(flag.stat().st_mtime)
                with mock.patch.object(d, "last_instagram_visit", lambda profile: stopped + timedelta(hours=visited_after)):
                    removed = d.recheck_logged_out("profile", stopped + timedelta(hours=2))
                text = flag.read_text() if flag.exists() else None
                return removed, check.call_count, text, d.last_recheck()[1]

    def test_new_login_starts_downloads_again(self):  # 2026-12-10: 47 runs stopped at the file instead
        self.assertEqual(self.run_it("ok"), (True, 1, None, ""))

    def test_no_request_when_nothing_changed(self):
        removed, requests_made, text, _ = self.run_it("ok", visited_after=-1)
        self.assertEqual((removed, requests_made), (False, 0))
        self.assertIn("logged the Pi out", text)

    def test_still_logged_out(self):
        removed, _, text, result = self.run_it("login")
        self.assertFalse(removed)
        self.assertIn("Log in to instagram.com", text)
        self.assertEqual(result, "login: the answer")

    def test_new_problem_changes_the_message(self):
        text = self.run_it("challenge")[2]
        self.assertIn("security check", text)
        self.assertIn("complete the check", text)

    def test_unknown_answer_keeps_the_stop(self):
        removed, _, text, result = self.run_it("unknown")
        self.assertEqual((removed, result), (False, "unknown: the answer"))
        self.assertIn("logged the Pi out", text)

    def test_network_down_is_not_a_test(self):
        self.assertEqual(self.run_it("network")[3], "")


class Run(unittest.TestCase):
    """download.main() on three posts that need downloading, with the downloads themselves faked."""

    def run_it(self, download_post, session):
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            links = [{"shortcode": f"New{n}", "type": "Reel", "url": "u", "sent_at": f"Dec 0{n}, 2026, 10:00 AM",
                      "caption": "", "downloaded": False, "error": False, "files": []} for n in (3, 2, 1)]
            links.append({"shortcode": "Good", "type": "Post", "url": "u", "sent_at": "Nov 01, 2026, 10:00 AM",
                          "caption": "", "downloaded": True, "error": False, "files": ["Good.jpg"]})
            (temp / "IG" / "2026-11-01_1000_Good").mkdir(parents=True)
            (temp / "IG" / "2026-11-01_1000_Good" / "Good.jpg").write_text("x")
            export = temp / "export.json"
            export.write_text(json.dumps({"links": links}))
            argv = ["download.py", "--json", str(export), "--ig-dir", str(temp / "IG"), "--quiet-hours", "",
                    "--daily-cap", "0", "--min-sleep", "0", "--max-sleep", "0"]
            patches = dict(LOGGED_OUT_FILE=temp / "LOGGED_OUT", BLOCKED_FILE=temp / "BLOCKED",
                           RECHECK_FILE=temp / "recheck.json", CAP_RETRY_FILE=temp / "cap.json",
                           load_firefox_cookies=lambda profile: {}, note_attempt=lambda path=None: None,
                           network_up=lambda: True, download_post=download_post,
                           check_session=mock.Mock(return_value=session))
            with mock.patch.multiple(d, **patches), mock.patch.object(sys, "argv", argv):
                code = d.main()
            after = {r["shortcode"]: r for r in json.loads(export.read_text())["links"]}
            read = lambda name: (temp / name).read_text() if (temp / name).exists() else ""  # noqa: E731
            return code, after, read("LOGGED_OUT"), read("BLOCKED"), patches["check_session"].call_count

    @staticmethod
    def two_bad_one_good(record, ig_dir, cookies, profile):
        if record["shortcode"] in ("New3", "New2"):
            raise RuntimeError(YTDLP_400)
        record.update(downloaded=True, error=False, files=["a.mp4"])

    @staticmethod
    def all_bad(record, ig_dir, cookies, profile):
        raise RuntimeError(YTDLP_400)

    def test_two_dead_posts_do_not_stop_the_run(self):
        code, after, logged_out, blocked, checks = self.run_it(self.two_bad_one_good, ("ok", "HTTP 200 with the post"))
        self.assertEqual((code, logged_out, blocked, checks), (1, "", "", 1))
        self.assertTrue(after["New1"]["downloaded"])
        self.assertIn("HTTP Error 400", after["New3"]["error"])

    def test_security_check_is_named_and_needs_you(self):  # 2026-11-18: was "posts kept failing", three times
        code, after, logged_out, blocked, _ = self.run_it(self.all_bad, ("challenge", "HTTP 400: challenge_required"))
        self.assertEqual((code, blocked), (d.LOGGED_OUT_EXIT, ""))
        self.assertIn("Instagram wants a security check (HTTP 400: challenge_required)", logged_out)
        self.assertIn("there is no file to delete", logged_out)
        self.assertFalse(after["New3"]["error"] or after["New2"]["error"])  # tried again after the check
        self.assertFalse(after["New1"]["downloaded"])  # the run stopped before the third post

    def test_unknown_answer_is_a_block_that_says_what_was_tried(self):
        code, after, logged_out, blocked, _ = self.run_it(self.all_bad, ("unknown", "HTTP 200 with a web page"))
        self.assertEqual((code, logged_out), (d.BLOCKED_EXIT, ""))
        reason = json.loads(blocked)["reason"]
        self.assertIn("Checked first: the Pi is online", reason)
        self.assertIn("HTTP 200 with a web page", reason)
        self.assertFalse(after["New3"]["error"])

    def test_posts_that_fail_on_their_own_keep_their_errors(self):
        code, after, _, blocked, checks = self.run_it(self.all_bad, ("ok", "HTTP 200 with the post"))
        self.assertEqual((code, blocked, checks), (1, "", 1))  # one streak of two, then one post left over
        self.assertTrue(all(after[name]["error"] for name in ("New3", "New2", "New1")))


class SecondRoute(unittest.TestCase):
    def fetch(self, first_error, api):
        record = {"shortcode": "Deo_-tjNueT", "type": "Reel", "url": "u", "sent_at": "Nov 17, 2026, 09:53 PM", "caption": ""}
        with tempfile.TemporaryDirectory() as temp, \
                mock.patch.object(d, "download_video", side_effect=RuntimeError(first_error)), \
                mock.patch.object(d, "dm_api_get", side_effect=api) as api_get, \
                mock.patch.object(d, "save_url", lambda url, path: path.write_text("video")), \
                mock.patch.object(d, "has_audio_stream", lambda video: False):
            try:
                d.download_post(record, Path(temp), {}, "profile")
                return record, api_get.call_count, None
            except Exception as exc:  # noqa: BLE001
                return record, api_get.call_count, str(exc)

    def test_reel_comes_from_the_app_api_when_ytdlp_fails(self):
        media = {"items": [{"code": "Deo_-tjNueT", "media_type": 2, "caption": {"text": "the caption"},
                            "video_versions": [{"url": "https://cdn/x.mp4", "width": 720, "height": 1280}]}]}
        record, calls, error = self.fetch(YTDLP_400, lambda *a: media)
        self.assertIsNone(error)
        self.assertEqual((calls, record["downloaded"], record["caption"]), (1, True, "the caption"))
        self.assertTrue(record["files"][0].endswith(".mp4"))

    def test_both_routes_fail_and_the_error_says_so(self):  # 2026-11-18
        _, calls, error = self.fetch(YTDLP_400, RuntimeError(f"HTTP 400 on /media/1/info/: {CHALLENGE}"))
        self.assertEqual(calls, 1)
        self.assertIn("first try, yt-dlp", error)
        self.assertEqual(d.classify(error), "login")  # so the session is checked right away, at the first post

    def test_gone_post_is_one_dead_post(self):
        _, _, error = self.fetch(YTDLP_400, RuntimeError(f"HTTP 400 on /media/1/info/: {GONE}"))
        self.assertEqual(d.classify(error), "post")

    def test_no_second_route_for_network_or_login_errors(self):
        for first in ("ERROR: [Instagram] x: Failed to parse JSON", "curl: (6) Could not resolve host: www.instagram.com"):
            self.assertEqual(self.fetch(first, lambda *a: {})[1], 0)


class Alerts(unittest.TestCase):
    def test_alert_says_what_to_do(self):
        with tempfile.TemporaryDirectory() as temp:
            flag, recheck = Path(temp) / "LOGGED_OUT", Path(temp) / "recheck.json"
            with mock.patch.object(d, "LOGGED_OUT_FILE", flag), mock.patch.object(d, "RECHECK_FILE", recheck), \
                    mock.patch.object(rp, "LOGGED_OUT_FILE", flag), mock.patch.object(rp, "phone_stop", lambda: None):
                d.mark_logged_out("HTTP 400: challenge_required", "challenge")
                key, text = rp.stop_alert()
                recheck.write_text(json.dumps({"at": "2026-11-19T10:00:00", "result": "challenge: HTTP 400"}))
                key2, text2 = rp.stop_alert()
        self.assertIn("Instagram wants a security check", text)
        self.assertIn("complete the check", text)
        self.assertNotIn("delete output/LOGGED_OUT", text)
        self.assertEqual(key, key2)  # a new test does not send the alert again
        self.assertIn("Tested again Thu Nov 19 10:00 AM: challenge: HTTP 400", text2)


if __name__ == "__main__":
    unittest.main()
