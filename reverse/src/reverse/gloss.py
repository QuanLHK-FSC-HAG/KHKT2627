"""Chieu nguoc (moi): chuyen cau tieng Viet thanh chuoi ky hieu VSL.

Chi dung 31 lop da xac minh trong dictionary.json (tu repo nguon).
Khong bia them tu: tu nao khong co trong tu dien thi danh van bang chu cai;
chu cai/dau nao khong co trong danh sach lop thi ghi vao `missing`.

Quy tac sap xep: giu nguyen thu tu cau tieng Viet (von tu hien tai chi co
chao hoi/gioi thieu nen chua ap dung chuyen doi ngu phap ky hieu day du).
Xem reverse/README.md.
"""

import json
import re
import sys
import unicodedata
from pathlib import Path

DICTIONARY_PATH = Path(__file__).resolve().parent / "dictionary.json"


def load_dictionary(path=DICTIONARY_PATH):
    """Doc dictionary.json (utf-8)."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_text(text):
    """Chuan hoa: NFC, chu thuong, bo dau cau, gom khoang trang."""
    text = unicodedata.normalize("NFC", text).lower()
    text = re.sub(r"[.,!?;:\"'()\[\]{}…]+", " ", text)
    return " ".join(text.split())


def fingerspell(word, dictionary):
    """Danh van mot tu thanh chuoi ky hieu chu cai + dau.

    Tra ve (signs, missing). Moi ky tu duoc tach NFD thanh chu cai goc
    + cac dau ket hop; chu cai goc phai co trong dictionary['letters'],
    dau ket hop phai co trong dictionary['combining_marks'].
    """
    letters = dictionary["letters"]
    combining = dictionary["combining_marks"]
    signs = []
    missing = []
    for ch in word:
        nfd = unicodedata.normalize("NFD", ch)
        base = nfd[0]
        marks = nfd[1:]
        if base in letters:
            signs.append(letters[base]["sign"])
        else:
            missing.append(base)
            continue
        for mark in marks:
            if mark in combining:
                signs.append(combining[mark])
            else:
                missing.append("dấu U+%04X" % ord(mark))
    return signs, missing


def vietnamese_to_signs(text, dictionary=None):
    """Chuyen cau tieng Viet thanh chuoi ky hieu.

    Tra ve dict:
      signs      — danh sach ten lop ky hieu theo thu tu can phat
      missing    — cac chu cai/dau khong co trong danh sach lop
      unverified — cac ky hieu co muc tu dien chua xac minh (verified=false)
      text       — cau sau khi chuan hoa
    """
    dictionary = dictionary or load_dictionary()
    words_map = dictionary["words"]
    max_phrase = max(len(key.split()) for key in words_map)
    norm = normalize_text(text)
    tokens = norm.split()
    signs, missing, unverified = [], [], []
    i = 0
    while i < len(tokens):
        matched = None
        for n in range(min(max_phrase, len(tokens) - i), 0, -1):
            phrase = " ".join(tokens[i:i + n])
            if phrase in words_map:
                matched = phrase
                break
        if matched:
            entry = words_map[matched]
            signs.append(entry["sign"])
            if not entry.get("verified", True):
                unverified.append(entry["sign"])
            i += len(matched.split())
        else:
            sub, miss = fingerspell(tokens[i], dictionary)
            signs.extend(sub)
            missing.extend(miss)
            i += 1
    return {
        "signs": signs,
        "missing": sorted(set(missing)),
        "unverified": sorted(set(unverified)),
        "text": norm,
    }


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else input("Cau tieng Viet: ")
    print(json.dumps(vietnamese_to_signs(text), ensure_ascii=False, indent=2))
