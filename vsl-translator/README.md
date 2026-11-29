# vsl-translator/ — chiều xuôi (ký hiệu → tiếng Việt)

## Tình trạng: CHƯA CÓ CODE — đang chờ bổ sung

Thư mục này sẽ chứa **bản gọn của repo nguồn
TongTaiTrung/vsl-translator-new** (giữ nguyên code, không sửa), gồm:

- `src/` (toàn bộ, kèm model MediaPipe trong
  `src/builtin/mediapipe_builtin/models/`)
- `external/vsl-web/` (toàn bộ, không kèm node_modules)
- `notebooks/`, `vault/`
- `runs/best/` — CHỈ `ensemble.pt` (7,1 MB), `classes.json`,
  `metrics.json`, `folds.json`, `samples.json`, `.run_name`
- `requirements.txt`, `pyproject.toml`, `.env.example`, `README.md` gốc

Loại bỏ: `runs/experiments/` (model trùng lặp), `runs/<timestamp>/`
(run cũ), `data/` (video thô nặng).

**Commit đã ghim:** `45f31297dec7ad6a67097e80852fea7bc92d1ab4`
(nhánh main duy nhất).

## Vì sao chưa có code

Khi clone repo nguồn về máy local, hệ thống báo nội dung vừa tải về
không qua được kiểm tra rủi ro thực thi (nội dung có thể chạy code
trong quá trình xử lý thông thường, ví dụ qua git hooks/filters) và
yêu cầu **thầy xác nhận rõ bằng lời** mới được tiếp tục xử lý nội dung
repo đó. Bản clone đã được xóa để tránh rủi ro; chưa có file code nào
được copy vào repo này.

## Cách bổ sung sau khi thầy xác nhận

```bash
git clone --filter=blob:none --no-checkout \
  https://github.com/TongTaiTrung/vsl-translator-new.git vsl-source
cd vsl-source
git sparse-checkout set src external notebooks vault runs/best \
  requirements.txt pyproject.toml .env.example README.md
git checkout 45f31297dec7ad6a67097e80852fea7bc92d1ab4
# copy nội dung (trừ .git) vào thư mục vsl-translator/ này
```

## Giấy phép

Repo nguồn **không có file LICENSE** — việc dùng lại cần xin phép tác
giả trước (xem `ATTRIBUTION.md`).
