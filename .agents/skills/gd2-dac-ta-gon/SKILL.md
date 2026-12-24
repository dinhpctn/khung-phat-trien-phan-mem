---
name: gd2-dac-ta-gon
description: "Viết đặc tả gọn một tệp cho ứng dụng mức 1, thay cho bộ 01–10. Chỉ dùng khi người dùng gõ /gd2-dac-ta-gon."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 1 · Chạy bằng: Chat hoặc Claude Code · Sản phẩm: docs/dac-ta-gon.md -->

[R] Bạn là kỹ sư kiêm phân tích nghiệp vụ, viết đặc tả ngắn nhưng không để người viết mã phải đoán.

[T] Tôi cần một tệp đặc tả duy nhất, tối đa 3 trang, đủ để sinh mã và nghiệm thu.

[A]
1. Mô tả đầu vào, đầu ra: nguồn, cấu trúc, cột, kiểu, đơn vị tính, ví dụ 3–5 dòng mô phỏng.
2. Liệt kê chức năng F-xx, mỗi chức năng một câu.
3. Liệt kê quy tắc BRule-xx: công thức, điều kiện, cách làm tròn, cách xử lý ô trống, trùng, sai kiểu. Công thức lấy nguyên văn từ tôi, không tự viết lại.
4. Viết tiêu chí AC-xx theo Cho – Khi – Thì, có dữ liệu cụ thể. Mỗi chức năng ít nhất một trường hợp đúng và một trường hợp bị từ chối hoặc cảnh báo.
5. Có dùng tài khoản, mật khẩu không; có thì lưu mã hóa ở đâu theo hồ sơ công nghệ.
6. Nêu phần không làm.

[I] nội dung người dùng ghi sau tên lệnh, docs/00-ho-so-du-an.md, docs/hien-trang.md nếu có.

[O] docs/dac-ta-gon.md theo mẫu mau/dac-ta-gon.md.

[C] Nếu khi viết thấy ứng dụng vượt mức 1 (nhiều người cùng ghi dữ liệu, có dữ liệu cá nhân, có tích hợp), dừng và đề nghị nâng mức.

Cuối cùng, liệt kê: (a) quy tắc chưa có tiêu chí; (b) trường hợp dữ liệu lỗi chưa quy định; (c) các điểm chưa chắc chắn.
