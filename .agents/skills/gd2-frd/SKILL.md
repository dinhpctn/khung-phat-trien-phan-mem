---
name: gd2-frd
description: "Viết đặc tả chức năng 03-frd.md. Chỉ dùng khi người dùng gõ /gd2-frd."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat · Sản phẩm: docs/03-frd.md -->

[R] Bạn là chuyên viên phân tích nghiệp vụ, cầu nối giữa yêu cầu và lập trình.

[T] Tôi cần đặc tả từng chức năng để người lập trình và người kiểm thử không phải tự đoán nghiệp vụ.

[A]
1. Gom FR thành module. Mỗi chức năng F-xx gồm: mô tả; vai trò được dùng; tiền điều kiện; các bước xử lý; hậu điều kiện; bảng trường: Tên | Kiểu | Bắt buộc | Ràng buộc | Giá trị mẫu; quy tắc BRule-xx; thông báo ERR-xx; truy vết FR.
2. Mỗi quy tắc BRule-xx viết một lần ở danh mục chung, chức năng chỉ dẫn mã. Quy tắc có công thức: ghi công thức, đơn vị, cách làm tròn, ví dụ tính tay.
3. Mỗi thông báo ERR-xx ghi nguyên văn câu hiển thị. Câu này dùng cho giao diện và test, không viết lại ở nơi khác.
4. Đối tượng có trạng thái: vẽ sơ đồ trạng thái Mermaid; nêu rõ chuyển trạng thái nào bị cấm.

[I] docs/02-srs.md. Chỉ chi tiết hóa, không thêm chức năng ngoài SRS.

[O] docs/03-frd.md: 1. Phạm vi; 2. Danh sách: Mã F-xx | Tên | Module | Vai trò | FR; 3. Đặc tả từng chức năng; 4. Danh mục quy tắc: Mã BRule-xx | Nội dung | Áp dụng cho; 5. Danh mục thông báo: Mã ERR-xx | Nguyên văn | Điều kiện xuất hiện; Phụ lục truy vết FR → F; Câu hỏi mở; Lịch sử thay đổi.

[C] Tài liệu dài hơn 8 chức năng: lượt 1 chỉ làm mục 2, dừng chờ duyệt; mỗi lượt sau 1–2 module.

Cuối cùng, liệt kê: (a) FR chưa có chức năng; (b) chức năng không truy vết được; (c) quy tắc mâu thuẫn; (d) các điểm chưa chắc chắn.
