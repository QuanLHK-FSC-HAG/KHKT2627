"""Logic phat chuoi clip ky hieu lien mach (chieu nguoc).

Khong giai ma video o day: module nay xay dung danh sach phat (playlist)
tu chuoi ky hieu + dieu khien trang thai phat (tiep/lui/tam dung/lap lai)
de giao dien web hoac script khac dung. Clip nao chua co file thi danh
dau 'missing' de giao dien hien the placeholder thay vi vo.
"""

import json
import sys
from pathlib import Path

DICTIONARY_PATH = Path(__file__).resolve().parent / "dictionary.json"
DEFAULT_CLIPS_DIR = Path(__file__).resolve().parents[2] / "assets" / "sign_clips"


def load_dictionary(path=DICTIONARY_PATH):
    """Doc dictionary.json (utf-8)."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _sign_entry(sign, dictionary):
    """Tim muc tu dien theo ten lop ky hieu (tu, chu cai, dau)."""
    for group in ("words", "letters", "diacritics"):
        for _key, entry in dictionary[group].items():
            if entry["sign"] == sign:
                return entry
    return None


def build_sequence(signs, dictionary=None, clips_dir=DEFAULT_CLIPS_DIR):
    """Xay danh sach phat tu chuoi ky hieu.

    Moi muc: {sign, clip (duong dan day du hoac None), status}
    status = 'ready' neu file clip ton tai, 'missing' neu khong.
    """
    dictionary = dictionary or load_dictionary()
    clips_dir = Path(clips_dir)
    sequence = []
    for sign in signs:
        entry = _sign_entry(sign, dictionary)
        clip_file = entry.get("clip") if entry else None
        clip_path = clips_dir / clip_file if clip_file else None
        ready = bool(clip_path and clip_path.is_file())
        sequence.append({
            "sign": sign,
            "clip": str(clip_path) if ready else None,
            "status": "ready" if ready else "missing",
        })
    return sequence


class ClipPlayer:
    """May phat chuoi clip: tien/lui/tam dung/lap lai."""

    def __init__(self, sequence, repeat=False):
        self.sequence = list(sequence)
        self.repeat = repeat
        self.index = 0
        self.paused = False

    def __len__(self):
        return len(self.sequence)

    def current(self):
        """Muc dang phat (None neu het chuoi)."""
        if not self.sequence or self.index >= len(self.sequence):
            return None
        return self.sequence[self.index]

    def is_finished(self):
        """True khi da phat het chuoi (khong lap)."""
        return not self.repeat and self.index >= len(self.sequence)

    def next(self):
        """Chuyen sang clip ke; het chuoi thi dung (hoac quay lai neu lap)."""
        if not self.sequence:
            return None
        if self.index < len(self.sequence) - 1:
            self.index += 1
        elif self.repeat:
            self.index = 0
        else:
            self.index = len(self.sequence)
        return self.current()

    def prev(self):
        """Quay lai clip truoc (khong lui qua dau)."""
        if self.sequence and self.index > 0:
            self.index -= 1
        return self.current()

    def pause(self):
        """Tam dung."""
        self.paused = True

    def resume(self):
        """Phat tiep."""
        self.paused = False

    def toggle_repeat(self):
        """Bat/tat lap lai chuoi."""
        self.repeat = not self.repeat
        return self.repeat

    def reset(self):
        """Phat lai tu dau."""
        self.index = 0
        self.paused = False


def write_concat_list(sequence, out_path):
    """Ghi file danh sach ghep cho ffmpeg (concat demuxer).

    Chi gom cac clip co file that. Tra ve so clip da ghi.
    Dung: ffmpeg -f concat -safe 0 -i <file> -c copy out.mp4
    """
    lines = []
    for item in sequence:
        if item["status"] == "ready" and item["clip"]:
            lines.append("file '%s'" % item["clip"])
    Path(out_path).write_text("\n".join(lines) + ("\n" if lines else ""),
                             encoding="utf-8")
    return len(lines)


if __name__ == "__main__":
    signs = json.loads(sys.argv[1]) if len(sys.argv) > 1 else []
    sequence = build_sequence(signs)
    print(json.dumps(sequence, ensure_ascii=False, indent=2))
