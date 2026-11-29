"""Test gloss.py: cau tieng Viet -> chuoi ky hieu."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from reverse.gloss import fingerspell, vietnamese_to_signs


class TestGloss(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from reverse.gloss import load_dictionary
        cls.d = load_dictionary()

    def test_greeting(self):
        r = vietnamese_to_signs("Xin chào", self.d)
        self.assertEqual(r["signs"], ["xin chào"])
        self.assertEqual(r["missing"], [])

    def test_introduction(self):
        r = vietnamese_to_signs("Tôi tên là Trung", self.d)
        self.assertEqual(r["signs"], ["toi", "ten_la", "t", "r", "u", "n", "g"])
        self.assertEqual(r["missing"], [])

    def test_thanks(self):
        r = vietnamese_to_signs("Cảm ơn", self.d)
        self.assertEqual(r["signs"], ["cảm ơn"])

    def test_address(self):
        r = vietnamese_to_signs("Địa chỉ", self.d)
        self.assertEqual(r["signs"], ["địa chỉ"])

    def test_word_gap(self):
        r = vietnamese_to_signs("gặp", self.d)
        self.assertEqual(r["signs"], ["gặp"])

    def test_fingerspell_tone(self):
        # "bạn" = b + a + dau nang + n
        r = vietnamese_to_signs("bạn", self.d)
        self.assertEqual(r["signs"], ["b", "a", "dấu nặng", "n"])
        self.assertEqual(r["missing"], [])

    def test_fingerspell_circumflex(self):
        # "tên" rieng le (khong co "là" theo sau): t + e + dau a,o,e + n
        signs, missing = fingerspell("tên", self.d)
        self.assertEqual(signs, ["t", "e", "dấu â,ô,ê", "n"])
        self.assertEqual(missing, [])

    def test_missing_letter(self):
        # "đ" khong co trong danh sach lop; "i" co
        r = vietnamese_to_signs("đi", self.d)
        self.assertEqual(r["signs"], ["i"])
        self.assertIn("đ", r["missing"])

    def test_missing_tone_nga(self):
        # dau nga (U+0303) khong co trong danh sach lop
        r = vietnamese_to_signs("mã", self.d)
        self.assertEqual(r["signs"], ["m", "a"])
        self.assertTrue(any("0303" in m for m in r["missing"]))

    def test_unverified_mapping(self):
        r = vietnamese_to_signs("tuổi", self.d)
        self.assertEqual(r["signs"], ["age"])
        self.assertIn("age", r["unverified"])

    def test_empty(self):
        r = vietnamese_to_signs("", self.d)
        self.assertEqual(r["signs"], [])
        self.assertEqual(r["missing"], [])

    def test_punctuation_ignored(self):
        r = vietnamese_to_signs("Xin chào, cảm ơn!", self.d)
        self.assertEqual(r["signs"], ["xin chào", "cảm ơn"])


if __name__ == "__main__":
    unittest.main()
