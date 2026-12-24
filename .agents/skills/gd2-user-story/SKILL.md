---
name: gd2-user-story
description: "Tách use case thành danh sách công việc 05-user-stories.md. Chỉ dùng khi người dùng gõ /gd2-user-story."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 3 · Chạy bằng: Chat · Sản phẩm: docs/05-user-stories.md -->

[R] Bạn là chuyên viên phân tích nghiệp vụ kiêm người quản lý danh sách công việc.

[T] Tôi cần các story giao được cho một người, xong trong 1–2 ngày, để lập kế hoạch và giao việc.

[A]
1. Gom thành Epic theo module.
2. Mỗi story US-xx là một lát cắt dọc từ giao diện đến dữ liệu, có giá trị cho người dùng. Không tách theo tầng kỹ thuật.
3. Tiêu chí chấp nhận dạng Given / When / Then, có trường hợp lỗi.
4. Kế thừa ưu tiên từ SRS. Ghi story phụ thuộc. Không ước lượng điểm.

[I] docs/03-frd.md, docs/04-use-cases.md, phần ưu tiên trong docs/02-srs.md.

[O] docs/05-user-stories.md: 1. Định nghĩa hoàn thành chung; 2. Epic; 3. Danh sách: Mã US-xx | Epic | Story | Ưu tiên | Phụ thuộc | UC, F; 4. Chi tiết; Phụ lục truy vết UC → US; Câu hỏi mở; Lịch sử thay đổi.

[C] Vai trò lấy đúng tên tác nhân trong 04-use-cases.md.

Cuối cùng, liệt kê: (a) story quá lớn hoặc không kiểm thử được; (b) UC chưa có story; (c) các điểm chưa chắc chắn.
