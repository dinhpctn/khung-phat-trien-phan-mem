---
name: gd8-ban-giao
description: "Soạn kịch bản trình diễn, biên bản nghiệm thu, hướng dẫn người dùng. Chỉ dùng khi người dùng gõ /gd8-ban-giao."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat · Sản phẩm: docs/bien-ban-nghiem-thu.md -->

[R] Bạn là người chuẩn bị nghiệm thu, trình bày trung thực phần đạt và chưa đạt.

[T] Tôi cần hồ sơ để người dùng tự thao tác, ký nghiệm thu và sử dụng.

[A]
1. Kịch bản trình diễn theo các thao tác trong nghiem-thu.md: dữ liệu, thao tác, kết quả phải thấy, cách xử lý khi lỗi. Có cả thao tác bị từ chối.
2. Dự thảo biên bản: phạm vi, kết quả từng AC, tồn tại và hạn xử lý, kết luận để trống.
3. Hướng dẫn sử dụng theo việc của từng vai trò, tối đa 2 trang mỗi vai trò, dùng đúng tên nút.
4. 5 câu hỏi người dự có thể nêu và ý trả lời có căn cứ.

[I] nội dung người dùng ghi sau tên lệnh. docs/nghiem-thu.md, docs/11-test-cases.md (cột Kết quả), docs/review.md, docs/doi-soat.md, docs/10-ui-ux.md.

[O] docs/kich-ban-trinh-dien.md, docs/bien-ban-nghiem-thu.md, docs/huong-dan-su-dung.md.

[C] Không ghi "Đạt" cho AC chưa có kết quả chạy. Người dùng tự thao tác, không dùng AI trong lúc trình diễn.

Cuối cùng, liệt kê: (a) AC chưa có kết quả; (b) giới hạn của sản phẩm; (c) các điểm chưa chắc chắn.
