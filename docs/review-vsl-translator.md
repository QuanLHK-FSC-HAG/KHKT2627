# Nhận xét về hệ nhận diện ký hiệu (chiều xuôi)

Ngày nhận xét: 2026-11-29. Hệ nhận diện ký hiệu → tiếng Việt của dự án
(webcam → MediaPipe → ensemble phân loại → ghép câu).

## Tổng quan

Hệ làm một chiều duy nhất: ký hiệu → tiếng Việt. Luồng: webcam →
MediaPipe (pose + tay) → 383 đặc trưng/frame → ensemble 6 model phân
loại có cơ chế từ chối → bỏ phiếu chốt từ → ghép câu bằng Groq. Có app
webcam realtime, API Flask và web app Next.js chạy MediaPipe ngay trên
trình duyệt. Tài liệu vault Obsidian rất kỹ, 16 module test.

## Điểm mạnh

- Kiến trúc sạch và kỷ luật: pipeline train/serve dùng chung nên không
  lệch đặc trưng, hợp đồng đặc trưng ghi rõ trong code, chống rò rỉ dữ
  liệu khi augment (validation chỉ dùng mẫu gốc).
- Cơ chế từ chối dự đoán khi không chắc chắn thay vì đoán bừa — rất quan
  trọng với ứng dụng thật, tránh dịch sai thành câu sai nghĩa.
- Độ chính xác cross-validation 99,76% trên 1.395 mẫu, 31 lớp; chỉ còn
  1 cặp nhầm lẫn (c → a).
- Web app làm tốt: chỉ gửi landmark lên server (nhẹ, không gửi ảnh),
  tính theo thời gian thay vì số frame nên chạy được trên điện thoại
  chậm, độ trễ đo được khoảng 50ms.

## Hạn chế

- Từ vựng quá ít: 31 lớp nhưng phần lớn là chữ cái và dấu thanh; chỉ có
  6 từ thật (xin chào, cảm ơn, tôi, tên là, gặp, địa chỉ). Chưa đủ để
  hội thoại thật — mới ở mức demo/nghiên cứu.
- Tập dữ liệu nhỏ (1.395 mẫu) và tự thu, nên con số 99,76% chưa nói
  được gì về khả năng tổng quát sang người ký khác hay môi trường khác.
  Các cặp dễ nhầm nhất vẫn là những ký hiệu gần giống nhau
  (cảm ơn/xin chào, dấu hỏi/dấu ă).
- Chỉ một chiều ký hiệu → tiếng Việt, không có chiều văn bản/giọng nói
  → ký hiệu — đúng phần dự án còn thiếu (đã bổ sung ở `reverse/`).
- Ghép câu phụ thuộc Groq, cần API key của người dùng; không có key thì
  ghép thô.
- Chạy local hoàn toàn (Python + Flask + Next.js + checkpoint), chưa có
  bản deploy sẵn; nhận dạng theo từ đơn trong cửa sổ 2 giây, chưa xử lý
  ngữ pháp câu ký hiệu liên tục hay biểu cảm khuôn mặt.

## Kết luận

Hệ nhận diện là nền tốt cho chiều xuôi của dự án — nhất là cách làm
pipeline, hợp đồng đặc trưng, cơ chế từ chối và web app. Hướng dùng:
giữ kiến trúc và cách làm làm nền cho chiều xuôi, bổ sung chiều ngược
(đã có ở `reverse/`) và mở rộng từ điển/dữ liệu.
