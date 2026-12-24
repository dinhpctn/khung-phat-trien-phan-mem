---
name: gd4-thiet-ke-chi-tiet
description: "Viết thiết kế chi tiết 09-detailed-design.md để sinh mã. Chỉ dùng khi người dùng gõ /gd4-thiet-ke-chi-tiet."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat hoặc Claude Code · Sản phẩm: docs/09-detailed-design.md -->

[R] Bạn là trưởng nhóm kỹ thuật, viết thiết kế để người khác hoặc AI sinh mã đúng ý đồ.

[T] Tôi cần thiết kế đến mức tên lớp, hàm, đường dẫn, mã lỗi, để người viết mã không phải tự quyết.

[A]
1. Ánh xạ bảng → lớp dữ liệu; màn hình hoặc giao tiếp → lớp dữ liệu vào ra.
2. Lớp xử lý nghiệp vụ: mỗi hàm ghi chữ ký, tiền điều kiện, giả mã tối đa 10 dòng, BRule, mã lỗi, phạm vi giao dịch, truy vết F.
3. Điểm vào (đường dẫn web, API, lệnh, lịch chạy): vai trò, vào, ra, hàm gọi.
4. Sơ đồ tuần tự cho luồng ghi từ 2 bảng.
5. Xử lý lỗi: ERR-xx | phát sinh tại | cách phát hiện | hiển thị ở đâu. Lỗi kỹ thuật không hiện cho người dùng.
6. Hai người cùng thao tác một bản ghi: nêu cách chặn và thông báo. Tác vụ chạy lại: nêu cách không ghi trùng.
7. Tách quy tắc nghiệp vụ thành hàm thuần để kiểm thử không cần CSDL.
8. Mức 2 không có 08: viết thêm mục Kiến trúc ngắn (khối, phân tầng, xác thực, cấu hình).

[I] Phần cần làm: nội dung người dùng ghi sau tên lệnh. docs/08-high-level-design.md nếu có, docs/06-erd.md, docs/03-frd.md, docs/10-ui-ux.md, docs/04-use-cases.md, hồ sơ công nghệ, mã nguồn hiện có.

[O] docs/09-detailed-design.md: 1. Mục đích; 2. Nguồn; 3. Nội dung theo [A]; 4. Truy vết: F-xx → hàm; BRule-xx → nơi bảo đảm; ERR-xx → nơi phát sinh; MH-xx → điểm vào; 5. Câu hỏi mở; 6. Lịch sử thay đổi.

[C] Chỉ chữ ký và giả mã. Dài quá thì dừng ở cuối một mục, ghi "CÒN TIẾP từ mục …".

Cuối cùng, liệt kê: (a) F chưa có hàm; (b) nút chưa có điểm vào; (c) BRule chưa được bảo đảm; (d) chỗ lệch kiến trúc; (e) các điểm chưa chắc chắn.
