# Nhận xét về repo TongTaiTrung/vsl-translator-new

Ngày nhận xét: 2026-11-29. Repo được nhận xét ở commit
`45f31297dec7ad6a67097e80852fea7bc92d1ab4` (nhánh main duy nhất).
Link: https://github.com/TongTaiTrung/vsl-translator-new

## Tổng quan

Repo làm một chiều duy nhất: ký hiệu → tiếng Việt. Luồng: webcam →
MediaPipe (pose + tay) → 383 đặc trưng/frame → ensemble 6 model phân
loại có cơ chế từ chối → bỏ phiếu chốt từ → ghép câu bằng Groq. Có app
webcam realtime, API Flask và web app Next.js chạy MediaPipe ngay trên
trình duyệt. Tài liệu vault Obsidian rất kỹ, 16 module test, commit mới
nhất 28/11 — repo đang làm tích cực.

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
  → ký hiệu — đúng phần dự án của thầy còn thiếu.
- Ghép câu phụ thuộc Groq, cần API key của người dùng; không có key thì
  ghép thô.
- Không có file LICENSE — nếu thầy muốn fork hay dùng lại thì nên hỏi
  tác giả trước.
- Chạy local hoàn toàn (Python + Flask + Next.js + checkpoint), chưa có
  bản deploy sẵn; nhận dạng theo từ đơn trong cửa sổ 2 giây, chưa xử lý
  ngữ pháp câu ký hiệu liên tục hay biểu cảm khuôn mặt.

## Kết luận

Đây là tài liệu tham khảo rất tốt cho chiều ký hiệu → tiếng Việt của dự
án thầy — nhất là cách làm pipeline, hợp đồng đặc trưng, cơ chế từ chối
và web app. Nhưng không lấy nguyên làm nền cho hệ thống hai chiều được:
thiếu chiều ngược, từ vựng ít, dữ liệu tự thu. Hướng dùng hợp lý nhất
là tham khảo kiến trúc và cách làm, và liên hệ tác giả nếu thầy muốn
hợp tác hoặc dùng chung dữ liệu.
