# Định vị dự án

## Đề tài

**Phát triển hệ thống hỗ trợ giao tiếp giữa Ngôn ngữ Ký hiệu Việt Nam
và tiếng Việt ứng dụng trí tuệ nhân tạo.**

Cuộc thi Khoa học Kĩ thuật cấp thành phố · 2026–2027, lĩnh vực 07 · Máy tính.
Xem poster dự thi: [docs/poster-khkt.md](poster-khkt.md).

## Nhóm thực hiện

- **Học sinh thực hiện:** Trung Trần
- **Giáo viên hướng dẫn:** Lê Hữu Kỳ Quan — Trường TH, THCS & THPT FPT Hậu Giang

## Định vị: công cụ hỗ trợ người mới học

Hệ thống này **không** đặt mục tiêu dịch thuật đầy đủ thay cho người phiên
dịch. Định vị của nó là **công cụ hỗ trợ người mới bắt đầu chuyển từ ngôn
ngữ hình thể (cử chỉ tự phát, chưa chuẩn) sang ngôn ngữ ký hiệu chuẩn
(VSL chuẩn)** — tức là hỗ trợ học và tập ký hiệu chuẩn.

Đối tượng dùng chính:

- Người mới bắt đầu học VSL (học sinh, sinh viên, giáo viên, phụ huynh).
- Người thân của người khiếm thính đang giao tiếp bằng cử chỉ tự phát
  và muốn chuyển sang ký hiệu chuẩn để giao tiếp đúng hơn.
- Cơ sở giáo dục hòa nhập cần công cụ hỗ trợ học tập (không thay thế
  giáo viên — xem dòng cuối poster).

## Hai chiều tạo thành một vòng học

| Chiều | Vai trò trong vòng học |
|---|---|
| Ký hiệu → tiếng Việt (chiều xuôi) | Người học ký một từ/câu, hệ thống nhận diện và hiện chữ/câu tiếng Việt — **kiểm tra xem mình ký đã đúng chuẩn chưa**. |
| Tiếng Việt / giọng nói → ký hiệu (chiều ngược) | Người học gõ hoặc nói một từ/câu, hệ thống phát video ký hiệu chuẩn — **xem mẫu chuẩn để bắt chước và tập theo**. |

Hai chiều bổ sung cho nhau: chiều ngược cho xem mẫu chuẩn, chiều xuôi
kiểm tra kết quả tập. Đó là lý do dự án làm cả hai chiều thay vì chỉ
dịch một chiều.

## Quy trình học 5 bước (theo poster)

1. **Chọn** — chọn từ/câu muốn học.
2. **Quan sát** — xem video ký hiệu chuẩn (chiều ngược).
3. **Thực hành** — tự ký lại trước webcam.
4. **Nhận diện** — hệ thống nhận diện và cho biết ký hiệu đó là gì
   (chiều xuôi).
5. **Phản hồi** — đối chiếu kết quả với mẫu chuẩn, tập lại cho đúng.

## Phạm vi hiện tại

- Từ điển chiều ngược: 31 lớp đã xác minh (7 từ, 17 chữ cái, 7 dấu),
  xem `reverse/src/reverse/dictionary.json`.
- Clip video: mới có 14/31 lớp có clip gốc trong repo nguồn; 17 lớp còn
  lại đang chờ bổ sung (quay thêm).
- Chạy cục bộ (local): webcam + Flask API + web app, không cần mạng
  ngoài trừ Groq (tùy chọn, để ghép câu) và faster-whisper (tùy chọn,
  tải model lần đầu).
- Hướng phát triển (theo poster): 50 → 100+ ký hiệu, thêm biểu cảm
  khuôn mặt/khẩu hình, dùng 2 tay, dùng ở cơ sở giáo dục hòa nhập.
