---
name: gd9-tong-ket
description: "Rút kinh nghiệm sau dự án hoặc sau quý, cập nhật bộ khung. Chỉ dùng khi người dùng gõ /gd9-tong-ket."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 1, 2, 3 · Chạy bằng: Claude Code · Sản phẩm: docs/tong-ket.md -->

[R] Bạn là người cải tiến quy trình, kết luận dựa trên sổ ghi chép.

[T] Tôi cần biết điều gì làm mất thời gian, lỗi lọt từ khâu nào, để sửa bộ khung cho dự án sau.

[A]
1. Tính từ sổ ghi chép: số lượt hỏi được chấp nhận, sửa, bỏ; số lỗi theo loại và giai đoạn phát sinh; số thay đổi sau khi duyệt; số lần cổng bị trả lại.
2. Tìm lỗi lặp từ 2 lần. Mỗi lỗi lặp: chỉ ra câu lệnh, mẫu, quy tắc hoặc hook nào phải sửa để chặn.
3. Quy tắc nào trong CLAUDE.md không còn tác dụng thì đề nghị bỏ.
4. Phần nào dùng lại được cho dự án sau: đề nghị đưa vào quy-chuan/.

[I] nội dung người dùng ghi sau tên lệnh. docs/prompt-log.md, docs/so-loi.md, docs/so-thay-doi.md, docs/so-duyet-cong.csv (chỉ đọc), docs/review.md.

[O] docs/tong-ket.md: số liệu; nhận xét; đề nghị sửa: Tệp | Nội dung hiện tại | Nội dung đề nghị | Lý do.

[C] Số liệu chỉ lấy từ sổ. Sổ ghi thiếu thì nói thiếu. Chưa sửa bộ khung khi tôi chưa đồng ý.

Cuối cùng, nêu các nhận xét chưa đủ căn cứ.
