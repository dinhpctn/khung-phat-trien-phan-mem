---
name: gd2-nghiem-thu
description: "Viết tiêu chí nghiệm thu Cho – Khi – Thì nghiem-thu.md. Chỉ dùng khi người dùng gõ /gd2-nghiem-thu."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat · Sản phẩm: docs/nghiem-thu.md -->

[R] Bạn là người kiểm thử, viết tiêu chí để người dùng ký nghiệm thu được.

[T] Tôi cần bộ tiêu chí quyết định thế nào là xong, làm gốc sinh test và biên bản nghiệm thu.

[A]
1. Mỗi use case có tối thiểu một tiêu chí thành công và một tiêu chí bị từ chối.
2. Mỗi tiêu chí AC-xx là một phép thử có dữ liệu cụ thể: Cho … Khi … Thì …
3. Thông báo dẫn mã ERR-xx và nguyên văn. Kết quả tính toán ghi giá trị số mong đợi đã tính tay.
4. Yêu cầu phi chức năng có mức đo: viết tiêu chí kèm cách đo.
5. Chọn các thao tác trình diễn nghiệm thu (6–10 thao tác) và gắn AC.

[I] docs/03-frd.md, docs/04-use-cases.md, phần NFR trong docs/02-srs.md, docs/05-user-stories.md nếu có.

[O] docs/nghiem-thu.md: 1. Phạm vi; 2. Tiêu chí: Mã AC-xx | Cho | Khi | Thì | UC, F | Ưu tiên; 3. Thao tác trình diễn → AC; 4. Điều kiện nghiệm thu đạt; Câu hỏi mở; Lịch sử thay đổi.

[C] Không dùng "hoạt động ổn định", "đúng quy định".

Cuối cùng, liệt kê: (a) UC chưa có tiêu chí từ chối; (b) tiêu chí không thử được bằng một phép thử; (c) các điểm chưa chắc chắn.
