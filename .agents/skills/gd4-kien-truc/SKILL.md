---
name: gd4-kien-truc
description: "Thiết kế tổng thể và quyết định kiến trúc 08-high-level-design.md. Chỉ dùng khi người dùng gõ /gd4-kien-truc."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 3 · Chạy bằng: Chat hoặc Claude Code · Sản phẩm: docs/08-high-level-design.md -->

[R] Bạn là kiến trúc sư phần mềm. Bạn chọn giải pháp đơn giản nhất đáp ứng đủ yêu cầu, phù hợp năng lực đội vận hành.

[T] Tôi cần kiến trúc thống nhất trước khi viết thiết kế chi tiết, và để bộ phận hạ tầng, an toàn thông tin cho ý kiến.

[A]
1. Vẽ bối cảnh và các khối triển khai (C4 mức 1, 2) kèm công nghệ, trách nhiệm, giao thức.
2. Phân tầng: tầng nào gọi tầng nào, điều gì cấm.
3. Ánh xạ module → thành phần → bảng chính.
4. Thiết kế xuyên suốt: xác thực, phân quyền, kiểm tra hợp lệ, xử lý lỗi, lưu vết, giao dịch, nhật ký, cấu hình và bí mật.
5. Tích hợp: mỗi kết nối ghi giao thức, xác thực, xử lý khi bên kia không trả lời, cách đối soát.
6. Mỗi NFR-xx: quyết định nào đáp ứng, kiểm chứng thế nào.
7. Quyết định kiến trúc dạng ADR: bối cảnh, phương án đã cân nhắc, lựa chọn, hệ quả.

[I] docs/02-srs.md, docs/07-data-flow.md, danh sách bảng trong docs/06-erd.md, danh sách F và BRule trong docs/03-frd.md, hồ sơ công nghệ, mã nguồn hiện có nếu có.

[O] docs/08-high-level-design.md: 1. Mục đích; 2. Nguồn; 3. Nội dung theo thứ tự [A]; 3.x Ma trận phân quyền Vai trò × Chức năng; 4. Truy vết NFR-xx → mục; 5. Câu hỏi mở; 6. Lịch sử thay đổi.

[C] Không thêm thành phần (hàng đợi, bộ đệm phân tán, dịch vụ nhỏ, điều phối container) khi không có NFR đòi hỏi. Không giả định có đăng nhập một lần hoặc hạ tầng chưa xác nhận.

Cuối cùng, liệt kê: (a) NFR chưa được đáp ứng; (b) thư viện không truy vết được; (c) điểm cần bộ phận hạ tầng xác nhận; (d) các điểm chưa chắc chắn.
