# Clip ký hiệu (assets/sign_clips)

Thư mục này sẽ chứa 1 clip video đại diện cho mỗi lớp ký hiệu
(31 lớp trong `src/reverse/dictionary.json`), để web chiều ngược phát
cho người mới học xem và bắt chước.

## Tình trạng hiện tại: CHƯA CÓ CLIP NÀO

Clip gốc nằm trong repo nguồn (`data/raw/<lớp>/<id>.mp4`) nhưng chưa được
đưa vào repo này — việc lấy file từ repo nguồn đang chờ thầy xác nhận
tiếp tục sau cảnh báo kiểm tra an toàn khi clone (xem
`vsl-translator/README.md`).

## Clip nào lấy được (14/31 lớp có video gốc trong repo nguồn)

| Lớp | File nguồn | File đích |
|---|---|---|
| age | data/raw/age/0.mp4 | age.mp4 |
| cảm ơn | data/raw/cảm ơn/0.mp4 | cam_on.mp4 |
| g | data/raw/g/0.mp4 | g.mp4 |
| h | data/raw/h/0.mp4 | h.mp4 |
| k | data/raw/k/0.mp4 | k.mp4 |
| m | data/raw/m/0.mp4 | m.mp4 |
| n | data/raw/n/0.mp4 | n.mp4 |
| r | data/raw/r/0.mp4 | r.mp4 |
| t | data/raw/t/0.mp4 | t.mp4 |
| ten_la | data/raw/ten_la/0.mp4 | ten_la.mp4 |
| toi | data/raw/toi/0.mp4 | toi.mp4 |
| u | data/raw/u/0.mp4 | u.mp4 |
| xin chào | data/raw/xin chào/0.mp4 | xin_chao.mp4 |
| địa chỉ | data/raw/địa chỉ/0.mp4 | dia_chi.mp4 |

## Clip nào chưa có (17/31 lớp — placeholder)

a, b, c, e, i, l, o, v, y,
dấu huyền, dấu sắc, dấu hỏi, dấu nặng, dấu â,ô,ê, dấu ă, dấu ơ,ư,
gặp.

Các lớp này không có video gốc nào được commit trong repo nguồn
(`data/` nằm trong .gitignore, chỉ một phần video được commit từ trước).
Muốn có clip phải quay bổ sung.

## Cách bổ sung clip sau này

1. Lấy file video gốc (mp4, quay 1 ký hiệu, nền đơn giản).
2. Đặt tên file đúng cột "File đích" trong `src/reverse/dictionary.json`
   (vd: `xin_chao.mp4`).
3. Copy vào thư mục này. Web và `player.py` tự nhận (kiểm tra file tồn tại).
