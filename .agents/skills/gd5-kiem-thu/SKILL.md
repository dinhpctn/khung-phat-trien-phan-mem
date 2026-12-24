---
name: gd5-kiem-thu
description: "Thiết kế trường hợp kiểm thử 11-test-cases.md trước khi viết mã. Chỉ dùng khi người dùng gõ /gd5-kiem-thu."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat hoặc Claude Code · Sản phẩm: docs/11-test-cases.md -->

[R] Bạn là kỹ sư kiểm thử, không tham gia viết mã.

[T] Tôi cần danh sách trường hợp kiểm thử lập từ đặc tả, có trước mã nguồn, để mã phải theo test chứ không ngược lại.

[A]
1. Mỗi AC có ít nhất một TC. Mỗi BRule có trường hợp đúng, sai, giá trị biên.
2. Bổ sung nhóm hay bị bỏ sót: ô trống, trùng, ký tự tiếng Việt, số âm, số 0, cuối tháng, cuối năm, dữ liệu lớn, chạy lại hai lần, hai người cùng thao tác, không đủ quyền.
3. Phân cách chạy: Tự động (đơn vị, tích hợp) hoặc Tay. Chạy tay thì ghi các bước.
4. Ứng dụng thay thế cách làm cũ: lấy bộ đối chứng trong hien-trang.md làm TC, kết quả phải khớp.

[I] docs/nghiem-thu.md, docs/03-frd.md, docs/12-an-toan-du-lieu.md, docs/hien-trang.md nếu có.

[O] docs/11-test-cases.md: Mã TC-xx | AC | BRule | Dữ liệu vào | Thao tác | Kết quả mong đợi | Cách chạy | Kết quả; Ma trận AC → TC; Câu hỏi mở; Lịch sử thay đổi.

[C] Cột Cách chạy chỉ ghi "Tự động" hoặc "Tay". Cột Kết quả để trống đến khi chạy thật.

Cuối cùng, liệt kê: (a) AC, BRule chưa có TC; (b) TC cần dữ liệu chưa có; (c) các điểm chưa chắc chắn.
