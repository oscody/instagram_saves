"""Routing tests for Instagram status and alert Telegram topics."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import status_report


class StatusRoutingTest(unittest.TestCase):
    @patch("status_report.subprocess.run")
    def test_status_uses_status_topic(self, run):
        run.return_value.returncode = 0
        status_report.send_hermes("status")
        self.assertEqual(run.call_args.args[0][3], "telegram:-1003669321180:1791")

    @patch("status_report.subprocess.run")
    def test_alert_can_use_alert_topic(self, run):
        run.return_value.returncode = 0
        status_report.send_hermes("alert", target=status_report.HERMES_ALERT_TARGET)
        self.assertEqual(run.call_args.args[0][3], "telegram:-1003669321180:1790")

    @patch("status_report.subprocess.run")
    def test_comment_messages_use_review_topic(self, run):
        import comment_gated
        run.return_value.returncode = 0
        self.assertTrue(comment_gated.send("IG comments: test"))
        self.assertEqual(run.call_args.args[0][3], "telegram:-1003669321180:1792")

    def test_comment_message_is_not_read_as_a_review_answer(self):
        import ig_review
        ids = {"P12": {"id": "P12"}, "D3": {"id": "D3"}}
        self.assertEqual(ig_review.answers_in('IG comments: I commented "save" on @x\'s post.', ids), [])


if __name__ == "__main__":
    unittest.main()