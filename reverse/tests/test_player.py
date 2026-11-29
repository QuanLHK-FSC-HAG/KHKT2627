"""Test player.py: thu tu phat, tam dung/lap lai, clip thieu."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from reverse.gloss import load_dictionary
from reverse.player import ClipPlayer, build_sequence, write_concat_list


class TestPlayer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = load_dictionary()

    def test_build_sequence_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            clips = Path(tmp)
            (clips / "xin_chao.mp4").write_bytes(b"fake")
            seq = build_sequence(["xin chào", "toi", "cảm ơn"], self.d, clips)
            self.assertEqual([s["sign"] for s in seq],
                             ["xin chào", "toi", "cảm ơn"])
            self.assertEqual(seq[0]["status"], "ready")
            self.assertEqual(seq[1]["status"], "missing")
            self.assertEqual(seq[2]["status"], "missing")
            self.assertIsNotNone(seq[0]["clip"])
            self.assertIsNone(seq[1]["clip"])

    def test_player_navigation(self):
        seq = [{"sign": "a", "clip": None, "status": "missing"},
               {"sign": "b", "clip": None, "status": "missing"},
               {"sign": "c", "clip": None, "status": "missing"}]
        p = ClipPlayer(seq)
        self.assertEqual(p.current()["sign"], "a")
        self.assertEqual(p.next()["sign"], "b")
        self.assertEqual(p.next()["sign"], "c")
        self.assertIsNone(p.next())
        self.assertTrue(p.is_finished())
        self.assertEqual(p.prev()["sign"], "c")
        p.reset()
        self.assertEqual(p.current()["sign"], "a")
        self.assertFalse(p.is_finished())

    def test_player_pause_resume(self):
        p = ClipPlayer([{"sign": "a", "clip": None, "status": "missing"}])
        self.assertFalse(p.paused)
        p.pause()
        self.assertTrue(p.paused)
        p.resume()
        self.assertFalse(p.paused)

    def test_player_repeat(self):
        seq = [{"sign": "a", "clip": None, "status": "missing"},
               {"sign": "b", "clip": None, "status": "missing"}]
        p = ClipPlayer(seq, repeat=True)
        p.next()
        self.assertEqual(p.next()["sign"], "a")  # quay lai dau
        self.assertFalse(p.is_finished())
        self.assertTrue(p.toggle_repeat() is False)

    def test_player_empty(self):
        p = ClipPlayer([])
        self.assertIsNone(p.current())
        self.assertIsNone(p.next())
        self.assertTrue(p.is_finished())

    def test_write_concat_list_only_ready(self):
        with tempfile.TemporaryDirectory() as tmp:
            clips = Path(tmp)
            (clips / "xin_chao.mp4").write_bytes(b"fake")
            seq = build_sequence(["xin chào", "toi"], self.d, clips)
            out = Path(tmp) / "concat.txt"
            n = write_concat_list(seq, out)
            self.assertEqual(n, 1)
            text = out.read_text(encoding="utf-8")
            self.assertIn("xin_chao.mp4", text)
            self.assertNotIn("toi", text)


if __name__ == "__main__":
    unittest.main()
