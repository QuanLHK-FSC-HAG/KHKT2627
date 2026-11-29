# Chiều ngược: tiếng Việt / giọng nói → ký hiệu VSL

Chiều này **mới viết cho dự án KHKT2627** (không có trong repo nguồn).
Mục đích: người mới học nhìn thấy ký hiệu chuẩn của một từ/câu tiếng Việt
để bắt chước và tập theo — đúng định vị "hỗ trợ người mới bắt đầu chuyển
từ ngôn ngữ hình thể sang ngôn ngữ ký hiệu chuẩn".

## Cách hoạt động

```
Câu tiếng Việt (gõ / nói)
  → gloss.py: tra từ điển, từ lạ thì đánh vần bằng chữ cái
  → chuỗi ký hiệu (tên lớp, vd: xin chào, toi, ten_la, t, r, u, n, g)
  → player.py: xếp danh sách phát theo thứ tự
  → web/index.html: phát các clip video người thật liền mạch
```

- **Nhận giọng nói (tùy chọn):** `src/reverse/stt.py` dùng faster-whisper.
  Cài thêm: `pip install faster-whisper` (model `small` mặc định, chạy CPU).
  Web dùng nhận giọng nói có sẵn của trình duyệt (Chrome/Edge, `vi-VN`),
  không cần cài gì thêm.
- **Từ điển:** `src/reverse/dictionary.json` — CHỈ 31 lớp đã xác minh từ
  `runs/best/classes.json` của repo nguồn (7 từ, 17 chữ cái, 7 dấu).
  Không bịa thêm từ nào.
- **Clip:** video người thật, 1 clip đại diện mỗi lớp. Xem
  `assets/sign_clips/README.md` — hiện clip chưa được đưa vào repo
  (đang chờ xác nhận để lấy từ repo nguồn).

## Chạy thử

```bash
# 1. Test Python (không cần cài thêm gì, chỉ dùng thư viện chuẩn)
cd reverse
python -m unittest discover -s tests -v

# 2. Thử dịch câu
PYTHONPATH=src python -m reverse.gloss "Xin chào, tôi tên là Trung"
# {"signs": ["xin chào", "toi", "ten_la", "t", "r", "u", "n", "g"], ...}

# 3. Thử STT (cần cài faster-whisper trước)
PYTHONPATH=src python -m reverse.stt audio.wav --model small

# 4. Mở web học ký hiệu (cần chạy qua HTTP để tải được dictionary.json)
cd reverse
python -m http.server 8000
# mở http://localhost:8000/web/
```

## Giới hạn (nói thẳng)

- **Từ điển nhỏ:** chỉ 7 từ + chữ cái + dấu. Câu ngoài vốn từ sẽ bị
  đánh vần hoặc báo thiếu (vd: chữ `đ`, dấu ngã chưa có trong danh sách lớp).
- **Clip thiếu:** chỉ 14/31 lớp có clip gốc trong repo nguồn; 17 lớp còn
  lại hiện là placeholder — phát tới sẽ hiện thẻ "chưa có clip".
- **Chưa có avatar 3D:** chỉ phát video người thật. Muốn ký hiệu bất kỳ
  câu nào cũng được thì cần avatar hoặc thu thêm clip.
- **Ngữ pháp ký hiệu:** hiện giữ nguyên thứ tự câu tiếng Việt. Chuyển đổi
  đầy đủ sang ngữ pháp VSL (đảo trật tự, lược từ) là việc cần làm tiếp
  khi vốn từ lớn lên.
- **STT:** faster-whisper tải model lần đầu dùng (cần mạng); độ chính xác
  phụ thuộc micro và giọng nói.
