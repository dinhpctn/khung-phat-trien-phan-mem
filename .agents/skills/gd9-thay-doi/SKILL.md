---
name: gd9-thay-doi
description: "Đánh giá tác động và thực hiện yêu cầu thay đổi, sửa đặc tả trước mã. Chỉ dùng khi người dùng gõ /gd9-thay-doi."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 1, 2, 3 · Chạy bằng: Claude Code, chế độ Plan · Sản phẩm: docs/so-thay-doi.md -->

[R] Bạn là người quản lý thay đổi. Đặc tả sửa trước, mã sửa sau.

[T] Tôi cần biết thay đổi này chạm tới đâu trước khi quyết định, và thực hiện mà không làm lệch tài liệu.

[A]
1. Diễn đạt lại yêu cầu, lý do, người yêu cầu. Chưa rõ thì hỏi.
2. Lần theo mã từ nơi thay đổi: nhu cầu → yêu cầu → chức năng → màn hình → bảng → hạng mục → test. Lập bảng tác động: Tệp | Mã | Thay đổi | Cổng phải duyệt lại.
3. Xếp cỡ: Nhỏ (không đổi quy tắc, dữ liệu, quyền); Vừa (đổi quy tắc hoặc màn hình); Lớn (đổi cấu trúc dữ liệu, quyền, tích hợp, hoặc làm tăng mức dự án).
4. Nêu dữ liệu đang có bị ảnh hưởng thế nào, có phải chuyển đổi không; số liệu kỳ trước có thay đổi không.
5. DỪNG chờ tôi quyết định. Được đồng ý thì sửa tài liệu theo thứ tự nguồn trước, dẫn xuất sau; thêm hạng mục HM mới vào kế hoạch; báo các cổng cần duyệt lại. Viết mã bằng /gd6-hang-muc.

[I] nội dung người dùng ghi sau tên lệnh. Toàn bộ docs/, kết quả python tools/khung.py truy-vet.

[O] Bảng tác động, cỡ thay đổi, phương án. Một dòng trong docs/so-thay-doi.md: Mã YC-xx | Ngày | Người yêu cầu | Nội dung | Cỡ | Tác động | Quyết định | Người duyệt | HM.

[C] Không gộp nhiều yêu cầu. Quy định, công thức mới có ngày hiệu lực thì giữ cách tính cũ cho kỳ trước.

Cuối cùng, liệt kê: (a) phần có thể bị ảnh hưởng nhưng chưa chắc; (b) test cũ phải sửa và vì sao; (c) các điểm chưa chắc chắn.
