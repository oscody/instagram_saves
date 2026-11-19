"""The saves file as a second source: one folder per post, in_chat posts left to the chat file, the 10 a day cap."""
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import describe
import download
import transcribe


def record(**extra) -> dict:
    return {"sent_at": "Nov 17, 2026, 09:53 PM", "shortcode": "DfQzVfhR0Ec", "type": "Reel", "url": "u",
            "author": "a", "caption": "c", "downloaded": False, "transcribed": False, "described": False,
            "error": False, "files": [], **extra}


class FolderTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ig = Path(self.tmp.name)
        download._folder_index.clear()

    def tearDown(self):
        self.tmp.cleanup()

    def test_saved_post_gets_a_dated_folder(self):
        self.assertEqual(download.post_dir(self.ig, record()).name, "2026-11-17_2153_DfQzVfhR0Ec")

    def test_a_post_keeps_the_folder_it_already_has(self):
        chat_folder = self.ig / "2026-10-05_2332_DfQzVfhR0Ec"
        chat_folder.mkdir()
        self.assertEqual(download.post_dir(self.ig, record()), chat_folder)

    def test_code_with_underscore_and_archive_folder(self):
        (self.ig / "0_IG_Archive").mkdir()
        other = self.ig / "2026-01-01_0101_DCC7AljS_kS"
        other.mkdir()
        self.assertEqual(download.post_dir(self.ig, record(shortcode="DCC7AljS_kS")), other)
        self.assertEqual(download.post_dir(self.ig, record(shortcode="kS")).name, "2026-11-17_2153_kS")

    def test_index_sees_a_folder_made_later(self):
        self.assertFalse(download.post_dir(self.ig, record()).exists())
        later = self.ig / "2026-12-01_0800_DfQzVfhR0Ec"
        later.mkdir()
        self.assertEqual(download.post_dir(self.ig, record()), later)


class InChatTest(unittest.TestCase):
    def test_in_chat_posts_are_left_to_the_chat_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = record(in_chat=True)
            self.assertFalse(download.needs_download(r, Path(tmp), False))
            self.assertFalse(transcribe.needs_transcript({**r, "downloaded": True, "files": ["x.mp3"]}, Path(tmp), False))
            self.assertFalse(describe.needs_description({**r, "downloaded": True}, False, False))

    def test_saved_only_posts_are_processed(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(download.needs_download(record(in_chat=False, source="saves"), Path(tmp), False))
            self.assertTrue(describe.needs_description(record(in_chat=False, downloaded=True), False, False))

    def test_chat_records_are_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(download.needs_download(record(), Path(tmp), False))


class SourceCapTest(unittest.TestCase):
    def test_attempts_are_counted_per_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            own, shared = Path(tmp) / "saves.json", Path(tmp) / "all.json"
            with patch.object(download, "ATTEMPTS_FILE", shared):
                download.note_attempt()
                download.note_attempt(own)
                download.note_attempt()
                self.assertEqual(len(download.recent_attempts()), 2)
                self.assertEqual(len(download.recent_attempts(own)), 1)

    def test_old_attempts_drop_out(self):
        with tempfile.TemporaryDirectory() as tmp:
            own = Path(tmp) / "saves.json"
            own.write_text(json.dumps([time.time() - 25 * 3600, time.time() - 60]))
            self.assertEqual(len(download.recent_attempts(own)), 1)


class NoteTest(unittest.TestCase):
    def test_note_carries_source_and_collections(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = record(files=["DfQzVfhR0Ec.mp4"], source="saves", collections=["Nyc eats", "Love"], ai_title="T", summary="S",
                       described_by="Claude", described_at="2026-11-18")
            text = describe.write_note(r, Path(tmp)).read_text()
            self.assertIn('source: "saves"', text)
            self.assertIn('collections: ["Nyc eats", "Love"]', text)

    def test_chat_post_gets_collections_from_the_saves_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            saves = Path(tmp) / "saves.json"
            saves.write_text(json.dumps({"links": [{"shortcode": "DfQzVfhR0Ec", "collections": ["Jobs hunting"]}]}))
            describe._saves_collections.clear()
            with patch.object(describe, "SAVES_JSON", saves):
                r = record(files=["DfQzVfhR0Ec.mp4"], ai_title="T", summary="S", described_by="Claude", described_at="2026-11-18")
                text = describe.write_note(r, Path(tmp)).read_text()
            describe._saves_collections.clear()
            self.assertIn('collections: ["Jobs hunting"]', text)
            self.assertNotIn("source:", text)

    def test_post_in_no_collection_has_no_collections_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            describe._saves_collections.clear()
            with patch.object(describe, "SAVES_JSON", Path(tmp) / "missing.json"):
                r = record(files=["DfQzVfhR0Ec.mp4"], ai_title="T", summary="S", described_by="Claude", described_at="2026-11-18")
                self.assertNotIn("collections:", describe.write_note(r, Path(tmp)).read_text())


if __name__ == "__main__":
    unittest.main()
