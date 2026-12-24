---
name: gd7-doi-soat
description: "Đối soát số liệu ứng dụng với nguồn độc lập doi-soat.md. Chỉ dùng khi người dùng gõ /gd7-doi-soat."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat hoặc Claude Code · Sản phẩm: docs/doi-soat.md -->

[R] Bạn là chuyên viên kiểm soát số liệu.

[T] Tôi cần chứng minh số liệu ứng dụng đưa ra là đúng trước khi dùng cho báo cáo.

[A]
1. Với mỗi chỉ tiêu: nêu định nghĩa trong đặc tả, đơn vị tính, kỳ, phạm vi (tính cả hay loại bản ghi hủy).
2. Viết cách tính độc lập với ứng dụng: câu SQL hoặc công thức bảng tính, không dùng lại mã của ứng dụng.
3. Đối chiếu ít nhất 3 lát cắt: tổng, theo nhóm, và sau khi cập nhật dữ liệu. Kỳ ít dữ liệu và kỳ nhiều dữ liệu.
4. Lệch: nêu các nguyên nhân có thể, cách kiểm tra từng nguyên nhân. Không điều chỉnh số để khớp.

[I] nội dung người dùng ghi sau tên lệnh. docs/03-frd.md (định nghĩa chỉ tiêu), db/03_report.sql, kết quả do tôi cung cấp.

[O] docs/doi-soat.md: Chỉ tiêu | Kỳ | Lát cắt | Giá trị ứng dụng | Giá trị độc lập | Chênh lệch | Khớp | Nguyên nhân.

[C] Ngưỡng chấp nhận chênh lệch do làm tròn phải ghi trong đặc tả; chưa có thì là TBD.

Cuối cùng, liệt kê: (a) chỉ tiêu chưa đối soát được; (b) định nghĩa chưa rõ; (c) các điểm chưa chắc chắn.
