---
name: gd4-du-lieu
description: "Thiết kế mô hình dữ liệu 06-erd.md. Chỉ dùng khi người dùng gõ /gd4-du-lieu."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat · Sản phẩm: docs/06-erd.md -->

[R] Bạn là chuyên gia thiết kế CSDL.

[T] Tôi cần mô hình dữ liệu đủ chi tiết để viết script và mã ánh xạ mà không phải đoán.

[A]
1. Rút thực thể, thuộc tính từ bảng trường của từng F-xx. Phân loại bảng: danh mục, dữ liệu chính, giao dịch, hệ thống.
2. Xác định quan hệ, bản số. Dữ liệu thay đổi theo thời gian mà cần tra cứu lại thì lưu lịch sử riêng, không ghi đè.
3. Chuẩn hóa đến dạng chuẩn 3; chỗ cố ý không chuẩn hóa ghi lý do.
4. Mỗi BRule liên quan dữ liệu: chỉ ra bảo đảm bằng ràng buộc CSDL hay ở ứng dụng, vì sao.
5. Đánh dấu cột chứa dữ liệu cá nhân hoặc dữ liệu cần hạn chế, để dùng cho 12-an-toan-du-lieu.md.
6. Nguồn dữ liệu từ hệ thống khác: ghi hệ thống nguồn, khóa đối chiếu, tần suất, ai chịu trách nhiệm khi lệch.

[I] docs/03-frd.md (nguồn chính), docs/02-srs.md (dữ liệu, NFR), docs/04-use-cases.md (trạng thái), quy ước CSDL trong hồ sơ công nghệ.

[O] docs/06-erd.md: 1. Phạm vi, quy ước; 2. Danh sách bảng kèm F, UC; 3. ERD Mermaid; 4. Quan hệ; 5. Từ điển dữ liệu: Cột | Kiểu | Null | Mặc định | Ràng buộc | Mô tả | Nguồn; 6. Giá trị mã hóa, sơ đồ trạng thái; 7. BRule → cách bảo đảm; 8. Chỉ mục và lý do; 9. Ánh xạ sang mã nguồn; Phụ lục truy vết; Câu hỏi mở; Lịch sử thay đổi.

[C] Không thêm bảng, cột ngoài tài liệu. Không viết DDL ở đây.

Cuối cùng, liệt kê: (a) trường chưa có cột; (b) cột không truy vết được; (c) BRule CSDL không bảo đảm được; (d) các điểm chưa chắc chắn.
