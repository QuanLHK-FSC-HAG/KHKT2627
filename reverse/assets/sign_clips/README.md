# Clip ký hiệu (assets/sign_clips)

Thư mục này sẽ chứa 1 clip video đại diện cho mỗi lớp ký hiệu
(31 lớp trong `src/reverse/dictionary.json`), để web chiều ngược phát
cho người mới học xem và bắt chước.

## Tình trạng hiện tại: CHƯA CÓ CLIP NÀO

Clip quay sẵn của dự án (1 clip đại diện mỗi lớp) chưa được đưa vào
repo này — đang chờ bổ sung.

## Clip đã có video quay sẵn, chờ đưa vào (14/31 lớp)

| Lớp | File đích |
|---|---|
| age | age.mp4 |
| cảm ơn | cam_on.mp4 |
| g | g.mp4 |
| h | h.mp4 |
| k | k.mp4 |
| m | m.mp4 |
| n | n.mp4 |
| r | r.mp4 |
| t | t.mp4 |
| ten_la | ten_la.mp4 |
| toi | toi.mp4 |
| u | u.mp4 |
| xin chào | xin_chao.mp4 |
| địa chỉ | dia_chi.mp4 |

## Clip nào chưa có (17/31 lớp — placeholder)

a, b, c, e, i, l, o, v, y,
dấu huyền, dấu sắc, dấu hỏi, dấu nặng, dấu â,ô,ê, dấu ă, dấu ơ,ư,
gặp.

Các lớp này chưa có clip quay sẵn. Muốn có clip phải quay bổ sung.

## Cách bổ sung clip sau này

1. Quay video 1 ký hiệu (mp4, nền đơn giản).
2. Đặt tên file đúng cột "File đích" trong `src/reverse/dictionary.json`
   (vd: `xin_chao.mp4`).
3. Copy vào thư mục này. Web và `player.py` tự nhận (kiểm tra file tồn tại).
