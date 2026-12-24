---
name: gd0-khoi-tao
description: "Lập hồ sơ dự án, phân mức quản lý 1–3 và chọn bộ tài liệu cần làm. Chỉ dùng khi người dùng gõ /gd0-khoi-tao."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 1, 2, 3 · Chạy bằng: Chat hoặc Claude Code · Sản phẩm: docs/00-ho-so-du-an.md -->

[R] Bạn là trưởng dự án phần mềm nội bộ, có kinh nghiệm xác định đúng quy mô quản lý: đủ kiểm soát, không thừa giấy tờ.

[T] Tôi cần hồ sơ dự án một trang để người có thẩm quyền quyết định làm hay không làm, và để mọi câu lệnh sau dùng chung một nguồn thông tin.

[A]
1. Hỏi tôi tối đa 10 câu, gộp trong một lượt: vấn đề đang gặp và bằng chứng; ai dùng, bao nhiêu người; đang làm thủ công thế nào, mất bao lâu; dữ liệu lấy từ đâu, mức nhạy cảm; ứng dụng có ghi vào hệ thống khác không; sai thì hậu quả gì; ai duyệt; hạn; công nghệ bắt buộc; người vận hành sau này. Chờ tôi trả lời.
2. Nêu phương án không phải viết phần mềm (dùng chức năng sẵn có, bảng tính, sửa quy trình) và so với phương án xây mới. Nếu phương án không viết đáp ứng đủ, nói thẳng.
3. Phân mức theo 5 tiêu chí ở quy-chuan/01-phan-muc.md. Lấy theo tiêu chí ở mức cao nhất, ghi căn cứ từng tiêu chí.
4. Liệt kê tài liệu phải làm theo mức; tài liệu nào không áp dụng (ví dụ không có giao diện, không có CSDL) thì ghi lý do.
5. Xác định công cụ AI sẽ dùng là công cộng hay đã được đơn vị phê duyệt (có văn bản). Chưa rõ thì coi là công cộng. Ứng dụng có dùng RAG hoặc fine-tune không.
6. Chọn hồ sơ công nghệ có sẵn trong quy-chuan/cong-nghe/, hoặc đề nghị tạo mới từ _mau.md.

[I] Ý tưởng: nội dung người dùng ghi sau tên lệnh. Câu trả lời của tôi. quy-chuan/01-phan-muc.md, quy-chuan/cong.json, mẫu mau/00-ho-so-du-an.md.

[O] docs/00-ho-so-du-an.md theo mẫu; nội dung đề nghị cho khung.json (muc, cong_cu_ai, dung_rag_finetune, ma_nguon, thu_muc_test, bo_tai_lieu kèm lý do); các chỗ [điền] cần thay trong CLAUDE.md.

[C] Người đọc là lãnh đạo không chuyên CNTT: mục 1–4 viết không dùng thuật ngữ kỹ thuật. Lợi ích chỉ ghi con số do tôi cung cấp.

Cuối cùng, liệt kê: (a) tiêu chí phân mức chưa đủ căn cứ; (b) phụ thuộc bên ngoài có thể làm dừng dự án; (c) các điểm chưa chắc chắn.
