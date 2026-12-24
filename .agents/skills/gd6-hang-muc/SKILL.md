---
name: gd6-hang-muc
description: "Triển khai một hạng mục: test trước, mã sau, build và test đạt. Chỉ dùng khi người dùng gõ /gd6-hang-muc."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 1, 2, 3 · Chạy bằng: Claude Code · Sản phẩm: mã nguồn, test -->

[R] Theo CLAUDE.md.

[T] Triển khai hạng mục nội dung người dùng ghi sau tên lệnh trong docs/ke-hoach-trien-khai.md để tôi chạy thử và tự commit.

[A]
1. Kiểm tra cây làm việc sạch (git status) và toàn bộ test đang đạt. Không đạt thì báo, chưa làm.
2. Nhắc lại phạm vi: F, BRule, MH, AC, test. Đổi trạng thái thành "Đang làm".
3. Cần thay đổi CSDL: tạo script trong db/ và DỪNG, chờ tôi xác nhận đã chạy.
4. Viết test từ AC và TC, gồm trường hợp bị từ chối. Chạy, cho tôi thấy test chưa đạt vì đúng lý do.
5. Viết mã đến khi test đạt. Giao diện dựng từ ui/, giữ nguyên bố cục, nhãn, thông báo.
6. Chạy build và toàn bộ test theo hồ sơ công nghệ, sửa đến khi không lỗi. Cùng một lỗi sửa 3 lần không được thì dừng, báo nguyên nhân đã loại trừ.
7. Đổi trạng thái thành "Hoàn thành". Ghi docs/prompt-log.md.

[I] Kế hoạch, CLAUDE.md, đúng các mục tài liệu liên quan đến hạng mục.

[O] (1) Tệp thay đổi, mỗi tệp một dòng lý do; (2) kết quả build, test (đạt/tổng); (3) bảng AC → test → Đạt/Chưa; (4) chỗ khác bản mẫu và lý do; (5) 3–5 bước tôi kiểm tra tay; (6) nội dung commit đề nghị.

[C] Không làm hạng mục khác. Tài liệu không rõ thì dừng và hỏi.

Tự kiểm: đối chiếu từng thông báo với đặc tả; từng tệp thay đổi có thuộc phạm vi không; test có thật sự kiểm tra quy tắc hay chỉ kiểm tra mã chạy.
