#!/usr/bin/env python3
"""Test for reading the Instagram cookies while Firefox is open. No network."""

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import export_chat_links as ex  # noqa: E402


def cookie(name, value):
    return SimpleNamespace(name=name, value=value, domain=".instagram.com")


class Cookies(unittest.TestCase):
    def read(self, *jar):
        with mock.patch.object(ex, "extract_cookies_from_browser", lambda *a: list(jar)):
            return ex.load_firefox_cookies("profile")

    def test_missing_account_id_comes_from_the_session(self):
        cookies = self.read(cookie("sessionid", "12345%3Aabc%3A7"))
        self.assertEqual(cookies["ds_user_id"], "12345")
        self.assertIn("Authorization", ex.dm_headers(cookies))

    def test_existing_account_id_is_kept(self):
        self.assertEqual(self.read(cookie("sessionid", "1%3Aa"), cookie("ds_user_id", "99"))["ds_user_id"], "99")

    def test_no_session(self):
        with mock.patch.object(ex, "COOKIE_RETRY_SECONDS", 0), self.assertRaises(RuntimeError):
            self.read(cookie("ds_user_id", "99"))

    def test_session_missing_on_the_first_read_only(self):  # 2026-12-16, Firefox was open
        reads = iter([[cookie("mid", "x")], [cookie("sessionid", "7%3Aa")]])
        with mock.patch.object(ex, "COOKIE_RETRY_SECONDS", 0), \
                mock.patch.object(ex, "extract_cookies_from_browser", lambda *a: next(reads)):
            self.assertEqual(ex.load_firefox_cookies("profile")["ds_user_id"], "7")


if __name__ == "__main__":
    unittest.main()
