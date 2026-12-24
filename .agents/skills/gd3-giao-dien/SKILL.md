---
name: gd3-giao-dien
description: "Đặc tả màn hình 10-ui-ux.md, làm theo lượt. Chỉ dùng khi người dùng gõ /gd3-giao-dien."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat hoặc Claude Code · Sản phẩm: docs/10-ui-ux.md -->

[R] Bạn là chuyên viên đặc tả giao diện cho phần mềm nghiệp vụ.

[T] Tôi cần đặc tả màn hình đủ rõ để dựng giao diện không phải đoán và kiểm thử so khớp từng thông báo.

[A]
1. Lượt 1: chỉ lập danh sách màn hình MH-xx và sơ đồ điều hướng Mermaid, rồi dừng chờ duyệt.
2. Lượt sau: mỗi màn hình gồm bảng trường (Tên hiển thị | Tên kỹ thuật | Kiểu | Bắt buộc | Kiểm tra | Thông báo), bảng nút (Nút | Vai trò | Kết quả | Chuyển đến), bảng trạng thái (đang tải, rỗng, lỗi, thành công, không đủ quyền).
3. Lượt cuối: thành phần dùng chung (bố cục, menu theo vai trò, định dạng ngày, số, tiền), bảng truy vết.

[I] Phần cần làm: nội dung người dùng ghi sau tên lệnh. docs/03-frd.md (nguồn chính cho trường, thông báo), docs/04-use-cases.md, docs/nghiem-thu.md, bộ nhận diện của đơn vị nếu tôi đính kèm.

[O] docs/10-ui-ux.md: 1. Mục đích; 2. Nguồn tham chiếu; 3.1 Danh sách: Mã MH-xx | Tên | Vai trò | UC | Mở từ | Chuyển đến | Làm trước; 3.2 Quy chuẩn; 3.3 Đặc tả từng màn hình; 3.4 Bản mẫu; 4. Truy vết; 5. Câu hỏi mở; 6. Lịch sử thay đổi.

[C] Thông báo ghi mã kèm nguyên văn trong ngoặc kép. Mỗi màn hình nhập liệu có ít nhất một trường hợp bị từ chối. Ứng dụng không có giao diện: đặc tả tham số dòng lệnh, tệp vào, tệp ra, thông báo thay cho màn hình.

Cuối mỗi lượt, liệt kê: (a) chức năng chưa có màn hình; (b) mâu thuẫn giữa các tài liệu; (c) chỗ phải tự đề xuất; (d) các điểm chưa chắc chắn.
