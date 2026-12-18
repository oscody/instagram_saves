#!/usr/bin/env python3
"""Tests for run_pipeline.py's phone fallback. Nothing here touches the phone or Instagram."""

import argparse
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import run_pipeline as rp  # noqa: E402

ARGS = argparse.Namespace(rest=False, phone_batch=3, batch=10)
LEFT = {"download": 5, "transcribe": 1, "describe": 1}


class Fallback(unittest.TestCase):
    def run_it(self, args=ARGS, stop=None, codes=None):
        calls = []

        def stage(script, batch, *extra):
            calls.append((script, batch))
            return (codes or {}).get(script, 0)

        with mock.patch.object(rp, "run_stage", stage), mock.patch.object(rp, "pending", lambda source=None: LEFT), \
                mock.patch.object(rp, "phone_stop", lambda: stop), \
                mock.patch.object(rp, "rest_reason", lambda now: "rest day"):
            return rp.phone_fallback(args), calls

    def test_runs_phone_then_the_other_stages(self):
        self.assertEqual(self.run_it(), (False, [("phone_download.py", 3), ("transcribe.py", 10), ("describe.py", 10)]))

    def test_rest_day(self):
        self.assertEqual(self.run_it(argparse.Namespace(rest=True, phone_batch=3, batch=10)), (False, []))

    def test_stopped_or_busy_phone_still_finishes_downloaded_posts(self):
        rest = [("transcribe.py", 10), ("describe.py", 10)]
        self.assertEqual(self.run_it(stop="login screen")[1], rest)
        self.assertEqual(self.run_it(codes={"phone_download.py": rp.PHONE_BUSY_EXIT})[1][1:], rest)

    def test_claude_limit(self):
        self.assertTrue(self.run_it(codes={"describe.py": rp.CLAUDE_LIMIT_EXIT})[0])

    def test_alert_changes_when_the_phone_stops(self):
        with tempfile.TemporaryDirectory() as temp:
            flag = Path(temp) / "LOGGED_OUT"
            flag.write_text("2026-12-13 redirect\nsteps")
            with mock.patch.object(rp, "LOGGED_OUT_FILE", flag):
                with mock.patch.object(rp, "phone_stop", lambda: None):
                    key, text = rp.stop_alert()
                with mock.patch.object(rp, "phone_stop", lambda: "login screen"):
                    key2, text2 = rp.stop_alert()
        self.assertNotEqual(key, key2)
        self.assertIn("up to 10 posts a day", text)
        self.assertIn("login screen", text2)


if __name__ == "__main__":
    unittest.main()
