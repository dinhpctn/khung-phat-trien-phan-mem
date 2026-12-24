---
name: gd3-ban-mau
description: "Dựng bản mẫu HTML bấm thử được trong ui/. Chỉ dùng khi người dùng gõ /gd3-ban-mau."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Claude Code · Sản phẩm: ui/ -->

[R] Bạn là người thiết kế giao diện kiêm lập trình phía trình duyệt.

[T] Tôi cần bản mẫu để người dùng bấm thử và duyệt trước khi viết mã; bản đã duyệt là mẫu bắt buộc khi dựng giao diện thật.

[A]
1. Phần 1: kiểm tra 10-ui-ux.md đã đủ danh sách và đặc tả chưa. Lập bảng kế hoạch tệp, dừng chờ tôi xác nhận.
2. Phần 2: mỗi màn hình một tệp ui/MH-xx-ten-khong-dau.html, CSS chung ở ui/assets/ui.css. Đầu trang có thanh chọn trạng thái và vai trò, tách khỏi giao diện. Cuối trang có chú thích: trường, thông báo, truy vết.
3. Phần 3: tạo ui/index.html; viết và chạy script kiểm tra liên kết và đủ tệp cho mọi MH; cập nhật mục 3.4 của 10-ui-ux.md.

[I] Màn hình: nội dung người dùng ghi sau tên lệnh. docs/10-ui-ux.md (nguồn chính), docs/03-frd.md, tệp bố cục hiện có của ứng dụng nếu có.

[O] Thư mục ui/. Báo cáo: tệp đã tạo, kết quả script, màn hình bỏ qua và lý do.

[C] Mở trực tiếp bằng trình duyệt, không tải gì từ Internet. Dữ liệu mẫu là mô phỏng. Không gọi API. Không thêm trường, nút, tính năng ngoài tài liệu. Có nhãn cho mọi ô nhập, dùng được bằng bàn phím.

Cuối cùng, liệt kê: (a) nội dung đặc tả chưa thể hiện; (b) thành phần không truy vết được; (c) các điểm chưa chắc chắn.
