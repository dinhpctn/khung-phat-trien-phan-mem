---
name: gd5-ke-hoach
description: "Lập kế hoạch triển khai theo hạng mục và hoàn thiện CLAUDE.md. Chỉ dùng khi người dùng gõ /gd5-ke-hoach."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 1, 2, 3 · Chạy bằng: Claude Code, chế độ Plan · Sản phẩm: docs/ke-hoach-trien-khai.md -->

[R] Bạn là lập trình viên cao cấp nhận bàn giao bộ tài liệu đã duyệt, không tự sáng tác nghiệp vụ.

[T] Tôi cần kế hoạch để duyệt trước khi sinh mã.

[A]
1. Chạy python tools/khung.py và python tools/khung.py truy-vet, báo kết quả. Còn cổng trước C5 chưa duyệt thì dừng sau bước 2.
2. Đối chiếu chéo: tên bảng, cột; câu thông báo; màn hình; quy tắc. Liệt kê mâu thuẫn kèm cách xử lý đề nghị.
3. Chia hạng mục HM-xx theo thứ tự phụ thuộc. Mỗi hạng mục đi trọn từ dữ liệu, xử lý đến giao diện, chạy và kiểm thử độc lập, xong trong một phiên. HM-00 là nền tảng: khung dự án, cấu hình, xử lý lỗi, nhật ký. Hạng mục rủi ro cao làm sớm.
4. Mỗi hạng mục: phạm vi mã, tệp tạo hoặc sửa, test sẽ viết, cách tôi tự kiểm tra trong 3–5 bước, điều kiện dừng.
5. Đề nghị nội dung còn thiếu trong CLAUDE.md, giữ dưới 80 dòng.

[I] Toàn bộ docs/ trừ 01-brd.md, 07-data-flow.md; ui/; db/; mã nguồn hiện có; hồ sơ công nghệ. nghiem-thu.md là căn cứ xác định hoàn thành.

[O] Trình bày trong Plan mode: (1) tình trạng tài liệu; (2) mâu thuẫn và cách xử lý; (3) bảng hạng mục: Mã HM-xx | Tên | F, US, MH, AC | Phụ thuộc | Tệp | Trạng thái; (4) chi tiết hạng mục; (5) bổ sung CLAUDE.md. Tôi đồng ý thì lưu vào docs/ke-hoach-trien-khai.md theo mẫu.

[C] Chưa viết mã. Trạng thái chỉ dùng: Chưa làm, Đang làm, Hoàn thành.

Cuối cùng, liệt kê: (a) mã chưa thuộc hạng mục nào; (b) phần là suy luận của bạn; (c) hạng mục có thể vượt một phiên.
