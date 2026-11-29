# Chiều xuôi — Nhận diện ký hiệu → tiếng Việt (`vsl-translator/`)

Phần nhận diện của dự án "Phát triển hệ thống hỗ trợ giao tiếp giữa Ngôn ngữ Ký hiệu Việt Nam và tiếng Việt ứng dụng trí tuệ nhân tạo" — Cuộc thi Khoa học Kĩ thuật cấp thành phố 2026–2027, lĩnh vực 07 · Máy tính.

Giáo viên hướng dẫn: Lê Hữu Kỳ Quan.

Chiều ngược (tiếng Việt → ký hiệu) ở thư mục `reverse/` của repo này.

## Luồng hoạt động

Video BGR → pad 1280×1280 → MediaPipe pose + hand → 383 đặc trưng/frame → chuỗi `(30, 434)` → ensemble phân loại có từ chối → bỏ phiếu → ghép câu tiếng Việt (Groq, tùy chọn).

Tài liệu đầy đủ là vault Obsidian ở [`vault/`](vault/Home.md) (mở thư mục `vault/` bằng Obsidian).

## Từ điển nhận diện

31 lớp: chữ cái, dấu thanh/dấu chữ và 6 từ thật (cảm ơn, gặp, ten_la, toi, xin chào, địa chỉ).

Mô hình tốt nhất (`runs/best/`): ensemble 6 mô hình, 1.395 mẫu, độ chính xác cross-validation trung bình 99,76% (các fold: 1,0 / 0,988 / 1,0 / 1,0 / 1,0), ngưỡng từ chối 0,2, 1 cặp nhầm lẫn duy nhất (c → a).

## Cấu trúc

- `src/` — code Python: trích đặc trưng, huấn luyện, dự đoán, app webcam, API Flask
- `external/vsl-web/` — web Next.js: MediaPipe chạy trong trình duyệt, chỉ gửi landmark lên API
- `notebooks/` — quy trình thu thập → trích đặc trưng → huấn luyện → dự đoán thời gian thực
- `vault/` — tài liệu Obsidian (kiến trúc, hợp đồng đặc trưng, quy trình)
- `runs/best/` — mô hình tốt nhất: `classes.json`, `folds.json`, `metrics.json`, `samples.json` (+ `ensemble.pt`, xem ghi chú bên dưới)

## Cài đặt

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt && .venv/bin/pip install -e .
```

## Quy trình

Chạy các notebook trong `notebooks/` theo thứ tự: `data_collect` → `reextract_features` (sau khi đổi extractor) → `augment_features` (tuỳ chọn) → `train` → `realtime_predict`.

## Dự đoán bằng Python

```python
from src.model.predict import VSLPredictor

predictor = VSLPredictor()  # runs/best/ensemble.pt hoặc truyền đường dẫn
result = predictor.predict_raw(raw_features)  # (frames, 383) float32
result = predictor.predict_frames(frames_bgr, fps=15)
# {"label", "confidence", "accepted", "probability_gap", "rejection_reason", "top": [...]}
```

Luồng liên tục: `predictor.open_stream(StreamConfig(...))` trả `VSLStreamSession`; mỗi client/camera một phiên.

## Chạy ứng dụng

```bash
.venv/bin/python -m src.app            # webcam
.venv/bin/python -m src.app.server     # API cho external/vsl-web
```

## Ghi chú

- File nhị phân chưa có trong repo này: `runs/best/ensemble.pt` (7,1 MB) và các mô hình MediaPipe trong `src/builtin/mediapipe_builtin/models/` (`hand_landmarker.task`, `pose_landmarker_full.task`, `blaze_face_short_range.tflite`). Cần tải lên bằng giao diện web GitHub thì mới chạy được dự đoán.
- Dữ liệu video thô (`data/`) và bộ test (`tests/`) không kèm theo bản này.
