# Poster KHKT

## Poster dự thi

- **Tên:** Poster KHKT — poster khoa học 1 trang, 5772×4329 px.
- **Người chia sẻ:** Trung Trần (tác giả repo vsl-translator).
- **Học sinh thực hiện:** Trung Trần
- **Giáo viên hướng dẫn:** Lê Hữu Kỳ Quan — Trường TH, THCS & THPT FPT Hậu Giang
- **Link Canva:** https://canva.link/ceaxlt5km53zjc6
- **Link chỉnh sửa (Canva):** https://www.canva.com/design/DAHcOaZRox4/2Xs8kzeDc5ALY1JYPJeqiw/edit
- **Cuộc thi:** CUỘC THI KHOA HỌC KĨ THUẬT CẤP THÀNH PHỐ · 2026–2027
- **Lĩnh vực:** 07 · Máy tính
- **Đề tài:** PHÁT TRIỂN HỆ THỐNG HỖ TRỢ GIAO TIẾP GIỮA NGÔN NGỮ KÝ HIỆU
  VIỆT NAM VÀ TIẾNG VIỆT ỨNG DỤNG TRÍ TUỆ NHÂN TẠO

> **Lưu ý:** file poster gốc (PDF/PNG) chưa có trong repo này vì Canva
> yêu cầu đăng nhập để tải. File gốc sẽ được bổ sung sau khi thầy/tác
> giả tải về từ Canva. Tài liệu này ghi lại link và tóm tắt nội dung
> poster để người đọc hiểu poster nói gì.

## Tóm tắt nội dung poster

### Vấn đề nghiên cứu và sự cấp thiết

- 69 trẻ khiếm thính; 23/31 học viên cần hỗ trợ; 2,21% khuyết tật nghe;
  116.000 trẻ điếc/nghe kém.
- Chuẩn quốc gia: Thông tư 17/2020, 5 thành tố ký hiệu.
- Mục tiêu, 3 câu hỏi nghiên cứu, phạm vi, 10 tiêu chí, phương pháp
  (5 phương pháp · 43 ngày).

### Pipeline nhận diện

Webcam → khung xương 21 điểm × 2 tay → đặc trưng 356 chiều/khung →
BiGRU + Attention → ký hiệu "camon 76,7%" → chữ tiếng Việt.

### Quy trình học 5 bước

Chọn → quan sát → thực hành → nhận diện → phản hồi. Hệ chạy hai chiều:
cử chỉ → chữ và câu → ký hiệu.

### Khối hệ thống

- BiGRU 48×2 + Attention + Focal Loss, tốt nhất epoch 25.
- Dữ liệu: 480 mẫu tự quay · 8 lớp; Train 336 / Val 72 / Test 72.
- Giao diện web chạy cục bộ.
- V1: 8 lớp (29/10); V2: 38 lớp (10/11).

### Thực nghiệm

3 đợt tại trung tâm: 06/11, 09/11, 10/11 (ảnh đã che mặt).

### Kết quả

- Val 100%, Test riêng 96,5%, hiện trường ~70%, tốc độ ~50%.
- Ma trận nhầm lẫn 203 mẫu, 100% đúng đường chéo.
- 10 tiêu chí: 7 đạt, 1 đạt kỹ thuật, 2 thăm dò.
- Sau thực nghiệm: V3 · 50 lớp.

### Kết luận và hướng phát triển

- Chạy hai chiều, chạy cục bộ, đã thực nghiệm; an toàn dữ liệu.
- Hướng phát triển: 50 → 100+ ký hiệu, thêm biểu cảm/khẩu hình,
  dùng 2 tay, dùng ở cơ sở giáo dục hòa nhập.
- Dòng cuối poster: **HỖ TRỢ HỌC TẬP · KHÔNG THAY THẾ GIÁO VIÊN**.

## Ghi chú về số liệu

Số liệu trên poster (356 đặc trưng/khung, 480 mẫu, 8 lớp V1, 38 lớp V2,
50 lớp V3) là các giai đoạn V1–V3 của dự án, **khác với số liệu của repo
code hiện tại** (383 đặc trưng/khung, 31 lớp, 1.395 mẫu). Tài liệu này
ghi đúng như poster nói, không gộp hay "sửa" cho khớp nhau.
