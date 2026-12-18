#!/usr/bin/env python3
"""Tests for the parts of phone_download.py that need no phone. Run: python -m unittest tests.test_phone_download"""

import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import phone_download as pd  # noqa: E402


def node(text="", desc="", id="", cls="TextView", box=(0, 0, 100, 100)):
    return {"text": text, "desc": desc, "id": id, "cls": cls, "box": box}


class Screens(unittest.TestCase):
    def test_parse_keeps_visible_instagram_nodes(self):
        xml = ('<hierarchy><node package="com.instagram.android" class="a.b.Button" text="Hi" content-desc="" '
               'resource-id="com.instagram.android:id/x" bounds="[0,1][20,30]"/>'
               '<node package="com.instagram.android" text="hidden" bounds="[0,0][0,0]"/>'
               '<node package="co.hinge.app" text="other" bounds="[0,0][9,9]"/></hierarchy>')
        self.assertEqual(pd.parse_nodes(xml), [node("Hi", id="x", cls="Button", box=(0, 1, 20, 30))])

    def test_kinds(self):
        photo = node(desc="Photo 2 of 10 by Someone, 5 likes", box=(0, 383, 1080, 1733))
        self.assertEqual(pd.screen_kind([node(id="clips_media_component")]), "reel")
        self.assertEqual(pd.screen_kind([photo]), "media")
        self.assertEqual(pd.screen_kind([node("iambogle"), node("Use another profile")]), "login")
        self.assertEqual(pd.screen_kind([node("Confirm it's you to log in")]), "challenge")
        self.assertEqual(pd.screen_kind([node("Sorry, this page isn't available.")]), "gone")
        self.assertEqual(pd.screen_kind([node("Instagram")]), "unknown")

    def test_caption_words_do_not_look_like_a_challenge(self):
        photo = node(desc="Photo by Someone, 5 likes", box=(0, 383, 1080, 1733))
        self.assertEqual(pd.screen_kind([photo, node("someone Try again later, this deal is not available")]), "media")

    def test_challenge_dialog_over_a_reel(self):
        self.assertEqual(pd.screen_kind([node(id="clips_media_component"),
                                         node("Try again later", id="igds_dialog_title")]), "challenge")

    def test_slide(self):
        slide = pd.slide_of([node(desc="Video 3 of 4 by A, 1 like", box=(0, 383, 1080, 1733)),
                             node(desc="Photo 4 of 4 by A, 1 like", box=(1000, 383, 1080, 1733))])
        self.assertEqual((slide["kind"], slide["n"], slide["total"]), ("Video", 3, 4))


class Captions(unittest.TestCase):
    def test_feed(self):
        self.assertEqual(pd.caption_from_feed([node("acc"), node("acc Full caption here")], "acc"), "Full caption here")
        self.assertEqual(pd.caption_from_feed([node("x")], ""), "")

    def test_panel(self):
        author = node("acc", id="clips_author_username", box=(160, 1068, 519, 1118))
        caption = node("acc said The whole\ncaption", cls="ViewGroup", box=(70, 1187, 997, 1236))
        comment = [node(desc="Go to bob's profile", box=(45, 1513, 146, 1614)),
                   node("bob said a comment", cls="ViewGroup", box=(183, 1557, 922, 1882)),
                   node("acc said thanks bob", cls="ViewGroup", box=(183, 1900, 922, 1950))]
        self.assertEqual(pd.caption_from_panel([author, caption] + comment), "The whole\ncaption")
        self.assertEqual(pd.caption_from_panel([author] + comment), "")


class Playback(unittest.TestCase):
    def test_window_of_one_play(self):
        # Opened at 100 s, starts at 103 s, 20 s long.
        samples = [(103 + t, t * 1000) for t in range(1, 20)] + [(124, 1000)]
        self.assertEqual(pd.playback_window(samples), (103, 123))
        self.assertIsNone(pd.playback_window(samples[:-1]))

    def test_small_step_back_is_not_a_loop(self):
        self.assertIsNone(pd.playback_window([(1, 1000), (2, 1900), (3, 1800), (4, 2900)]))

    def test_find_loop(self):
        rng = np.random.default_rng(1)
        clip = np.cumsum(rng.normal(0, 12, (120, 200)), axis=0) % 255  # 12 s at 10 fps
        loading = np.zeros((35, 200))
        start, length = pd.find_loop(np.concatenate([loading] + [clip] * 4), 10)
        self.assertAlmostEqual(length, 12.0, places=1)
        self.assertAlmostEqual(start, 3.5, delta=0.2)

    def test_no_loop(self):
        self.assertIsNone(pd.find_loop(np.full((600, 200), 80), 10))  # a still picture
        self.assertIsNone(pd.find_loop(np.random.default_rng(2).uniform(0, 255, (600, 200)), 10))


class Stop(unittest.TestCase):
    def test_stop_file(self):
        with tempfile.TemporaryDirectory() as temp, mock.patch.object(pd, "PHONE_STOP_FILE", Path(temp) / "PHONE_STOP"):
            self.assertIsNone(pd.phone_stop())
            pd.mark_phone_stop("login", None)
            self.assertIn("login", pd.phone_stop())
            past = (datetime.now().astimezone() - timedelta(hours=1)).isoformat()
            pd.PHONE_STOP_FILE.write_text(json.dumps({"until": past, "reason": "x"}))
            self.assertIsNone(pd.phone_stop())
            self.assertFalse(pd.PHONE_STOP_FILE.exists())
            pd.PHONE_STOP_FILE.write_text("broken")
            self.assertIn("not readable", pd.phone_stop())


if __name__ == "__main__":
    unittest.main()
