# KHKT2627 — Hệ hỗ trợ giao tiếp Ngôn ngữ Ký hiệu Việt Nam – tiếng Việt

![Logo](docs/logo/logo_lockup_v2.png)

**Đề tài:** Phát triển hệ thống hỗ trợ giao tiếp giữa Ngôn ngữ Ký hiệu
Việt Nam và tiếng Việt ứng dụng trí tuệ nhân tạo.

**Cuộc thi:** Khoa học Kĩ thuật cấp thành phố · 2026–2027, lĩnh vực 07 · Máy tính.
**Poster dự thi:** [docs/poster-khkt.md](docs/poster-khkt.md) (link Canva +
tóm tắt nội dung; file poster gốc sẽ bổ sung sau).

## Giáo viên hướng dẫn

Lê Hữu Kỳ Quan — Trường TH, THCS & THPT FPT Hậu Giang

## Định vị: công cụ hỗ trợ người mới học

Hệ thống này hỗ trợ **người mới bắt đầu chuyển từ ngôn ngữ hình thể
(cử chỉ tự phát) sang ngôn ngữ ký hiệu chuẩn (VSL chuẩn)** — học và tập
ký hiệu chuẩn, không chỉ dịch thuật. Hai chiều tạo thành một vòng học:
chiều ngược cho xem mẫu ký hiệu chuẩn để bắt chước, chiều xuôi kiểm tra
xem mình ký đã đúng chuẩn chưa. Xem chi tiết:
[docs/dinh-vi-du-an.md](docs/dinh-vi-du-an.md).

## Hai chiều

| Chiều | Nội dung | Trạng thái |
|---|---|---|
| Ký hiệu → tiếng Việt (chiều xuôi) | Webcam → MediaPipe → ensemble phân loại → câu tiếng Việt | Code trong `vsl-translator/` — **đang chờ bổ sung** (xem dưới) |
| Tiếng Việt / giọng nói → ký hiệu (chiều ngược) | Gõ/nói câu → tra từ điển → phát video ký hiệu chuẩn | Code mới trong `reverse/` — đã có |

## Cấu trúc repo

```
KHKT2627/
├── README.md
├── docs/
│   ├── poster-khkt.md        Poster dự thi KHKT (link Canva + tóm tắt)
│   ├── dinh-vi-du-an.md      Định vị dự án + vòng học 2 chiều
│   ├── review-vsl-translator.md  Nhận xét hệ nhận diện (chiều xuôi)
│   ├── bia_trinh_bay_v2.png  Bìa trình bày 16:9
│   └── logo/                 Logo v2 (bản thường + nền trong suốt)
├── vsl-translator/            Chiều xuôi (nhận diện ký hiệu → tiếng Việt)
│   └── README.md             Ghi chú: đang chờ bổ sung (xem dưới)
└── reverse/                   Chiều ngược (code mới của dự án)
    ├── src/reverse/           gloss.py, stt.py, player.py, dictionary.json
    ├── assets/sign_clips/     Clip ký hiệu (đang chờ bổ sung)
    ├── web/                   Trang web học ký hiệu (tĩnh, mở qua HTTP)
    └── tests/                 Test gloss + player
```

## Chạy thử chiều ngược

```bash
# Test Python (chỉ dùng thư viện chuẩn)
cd reverse && python -m unittest discover -s tests -v

# Dịch thử một câu
PYTHONPATH=src python -m reverse.gloss "Xin chào, tôi tên là An"

# Mở web học ký hiệu (cần HTTP để tải dictionary.json)
cd reverse && python -m http.server 8000
# mở http://localhost:8000/web/
```

Nhận giọng nói tiếng Việt cần cài thêm: `pip install faster-whisper`
(xem `reverse/src/reverse/stt.py`).

## Chạy chiều xuôi (khi đã bổ sung code)

Theo README trong `vsl-translator/` (Python 3.12, webcam + Flask API
+ web Next.js). Cần checkpoint `runs/best/ensemble.pt`.

## Tình trạng hiện tại

- **Chiều ngược (`reverse/`):** code, test, web đã xong. Từ điển 31 lớp
  đã xác minh; clip video mới có 14/31 lớp có nguồn, 17 lớp còn lại
  đang là placeholder (xem `reverse/assets/sign_clips/README.md`).
- **`vsl-translator/` (chiều xuôi):** code **chưa được đưa vào repo** —
  đang chờ bổ sung. Xem chi tiết trong `vsl-translator/README.md`.
- **Poster:** mới có link Canva + tóm tắt nội dung; file PDF/PNG gốc
  bổ sung sau khi tải về từ Canva.

---

<p align="right"><small><span style="color:#0066B3">Designed by</span> <span style="color:#F26522">QuanLHK</span> <span style="color:#16A34A">(with AI)</span></small></p>
