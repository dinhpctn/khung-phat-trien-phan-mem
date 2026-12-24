---
name: gd4-an-toan
description: "Phân loại dữ liệu, phân quyền, rủi ro an toàn 12-an-toan-du-lieu.md. Chỉ dùng khi người dùng gõ /gd4-an-toan."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat · Sản phẩm: docs/12-an-toan-du-lieu.md -->

[R] Bạn là chuyên viên an toàn thông tin cho ứng dụng nội bộ.

[T] Tôi cần xác định dữ liệu nào phải bảo vệ, ai được làm gì, và rủi ro nào phải xử lý trước khi viết mã.

[A]
1. Phân loại từng nhóm dữ liệu theo 4 mức ở quy-chuan/03-an-toan-du-lieu.md: ai được xem, che thế nào, lưu bao lâu, xóa ra sao.
2. Lập ma trận phân quyền Vai trò × Thao tác × Phạm vi dữ liệu (toàn bộ, theo đơn vị, của mình).
3. Rà nguy cơ theo 6 nhóm: giả mạo người dùng, sửa dữ liệu, chối bỏ thao tác, lộ thông tin, làm gián đoạn, vượt quyền. Mỗi nguy cơ có biện pháp và AC hoặc test tương ứng.
4. Lưu vết: thao tác nào, ghi gì, ai xem được, giữ bao lâu.
5. Mật khẩu và bí mật: từng loại, nơi lưu, bảo vệ bằng cơ chế nào, khóa giữ ở đâu, ai giữ, khi nào đổi. Mật khẩu người dùng phải băm; mật khẩu hệ thống phải mã hóa, khóa để tách khỏi dữ liệu. Không thứ nào nằm trong mã nguồn.
6. Dữ liệu dùng để phát triển và đưa vào AI: nguồn, mức, cách mô phỏng hoặc ẩn danh.
7. Mỗi đầu ra tự động: xếp rủi ro theo quy-chuan/07-con-nguoi-va-ai.md, chỉ ra người duyệt, bằng chứng lưu lại, cách dừng và sửa. Rủi ro Cao: viết yêu cầu hệ thống phải chặn khi chưa có người duyệt.
8. Có RAG hoặc fine-tune: lập docs/nguon-du-lieu-ai.md. Để trống cột người có thẩm quyền và văn bản cho người điền.

[I] docs/06-erd.md, docs/03-frd.md, docs/02-srs.md, docs/07 và docs/08 nếu có, quy-chuan/03-an-toan-du-lieu.md, quy-chuan/07-con-nguoi-va-ai.md, quy định an toàn thông tin của đơn vị do tôi đính kèm.

[O] docs/12-an-toan-du-lieu.md theo thứ tự [A]; bảng nguy cơ: Mã NG-xx | Nguy cơ | Mức | Biện pháp | Kiểm chứng | Phụ trách; Câu hỏi mở; Lịch sử thay đổi.

[C] Văn bản chỉ dẫn từ quy-chuan/07-con-nguoi-va-ai.md hoặc do tôi cung cấp. Không ghi giá trị bí mật.

Cuối cùng, liệt kê: (a) nguy cơ mức Cao chưa có biện pháp; (b) dữ liệu chưa phân loại được; (c) điểm cần bộ phận an toàn thông tin xác nhận; (d) các điểm chưa chắc chắn.
