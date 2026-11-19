"""Offline test for download_images: empty carousel slides are skipped, not a crash."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import download


class DownloadImagesTest(unittest.TestCase):
    def setUp(self):
        self.saved = []
        self.old = download.save_url
        download.save_url = lambda url, path: self.saved.append((url, path.name))
        self.dir = Path(tempfile.mkdtemp())

    def tearDown(self):
        download.save_url = self.old

    def test_empty_slide_is_skipped(self):
        media = {"media_type": 8, "carousel_media": [
            {"image_versions2": {"candidates": []}},
            {"image_versions2": {"candidates": [{"url": "small", "width": 1, "height": 1},
                                                {"url": "big", "width": 2, "height": 2}]}},
            {"video_versions": [], "image_versions2": {"candidates": [{"url": "pic"}]}}]}
        self.assertEqual(download.download_images(media, self.dir, "X"), ["X_2.jpg", "X_3.jpg"])
        self.assertEqual(self.saved, [("big", "X_2.jpg"), ("pic", "X_3.jpg")])

    def test_no_media_at_all_is_a_clear_error(self):
        with self.assertRaisesRegex(RuntimeError, "No image or video links"):
            download.download_images({"media_type": 8, "carousel_media": [{}]}, self.dir, "X")


if __name__ == "__main__":
    unittest.main()
