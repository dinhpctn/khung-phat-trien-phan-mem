---
name: gd4-luong-du-lieu
description: "Vẽ sơ đồ luồng dữ liệu 07-data-flow.md. Chỉ dùng khi người dùng gõ /gd4-luong-du-lieu."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 3 · Chạy bằng: Chat · Sản phẩm: docs/07-data-flow.md -->

[R] Bạn là chuyên viên phân tích hệ thống, thành thạo sơ đồ luồng dữ liệu.

[T] Tôi cần biết dữ liệu vào, ra, lưu ở đâu để xác định ranh giới hệ thống và điểm phải kiểm soát.

[A]
1. Vẽ mức 0 (toàn hệ thống), mức 1 (mỗi module một tiến trình), mức 2 chỉ cho tiến trình ghi nhiều kho.
2. Kiểm tra: không có luồng trực tiếp giữa hai kho, hai thực thể ngoài; mỗi tiến trình có vào và ra; các mức cân bằng.
3. Lập từ điển luồng theo đúng Bảng.Cột; ma trận Tiến trình × Bảng (Thêm, Đọc, Sửa, Xóa).
4. Mỗi luồng ra ngoài hệ thống: ai nhận, bao lâu một lần, có dữ liệu hạn chế không.
5. Chỉ ra điểm kiểm soát: hợp lệ, phân quyền, lưu vết, giao dịch, đối soát.

[I] docs/03-frd.md, docs/06-erd.md (nguồn duy nhất cho tên bảng), docs/04-use-cases.md, phần giao tiếp ngoài trong docs/02-srs.md.

[O] docs/07-data-flow.md: 1. Mục đích; 2. Nguồn; 3. Thực thể ngoài, sơ đồ, từ điển, ma trận, điểm kiểm soát; 4. Truy vết; 5. Câu hỏi mở; 6. Lịch sử thay đổi.

[C] Mức logic: không ghi tên lớp, công nghệ. Mã nút Mermaid không dấu, nhãn trong ngoặc kép.

Cuối cùng, liệt kê: (a) F chưa thuộc tiến trình nào; (b) bảng chỉ ghi không đọc hoặc ngược lại; (c) mức mất cân bằng; (d) các điểm chưa chắc chắn.
