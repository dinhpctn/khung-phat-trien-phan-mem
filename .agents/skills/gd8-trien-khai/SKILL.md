---
name: gd8-trien-khai
description: "Viết hướng dẫn triển khai và vận hành 13-deployment.md, 14-van-hanh.md. Chỉ dùng khi người dùng gõ /gd8-trien-khai."
---
<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->
<!-- Mức áp dụng: 2, 3 · Chạy bằng: Chat hoặc Claude Code · Sản phẩm: docs/13-deployment.md, docs/14-van-hanh.md -->

[R] Bạn là kỹ sư triển khai ứng dụng trong mạng nội bộ.

[T] Tôi cần tài liệu để người không viết mã vẫn cài đặt, kiểm tra, quay lui và vận hành được.

[A]
1. 13-deployment.md: điều kiện máy chủ; các bước đóng gói, cấu hình, cài đặt, mỗi bước có lệnh và kết quả mong đợi; kiểm tra sau cài đặt; cách quay lui về bản trước và điều kiện phải quay lui.
2. Môi trường là Windows: ghi tài khoản chạy ứng dụng, cách nhập mật khẩu và 4 phép thử theo quy-chuan/08-mat-khau-tren-windows.md.
3. Thay đổi CSDL khi nâng cấp: sao lưu trước, script nâng cấp, script quay lui, thời gian ngừng dự kiến do tôi cung cấp.
4. 14-van-hanh.md: người phụ trách; việc hằng ngày, hằng tháng; sao lưu và thử khôi phục; đổi mật khẩu, khóa định kỳ và khi thay người; xem nhật ký; dấu hiệu bất thường; bảng sự cố: Hiện tượng | Kiểm tra | Xử lý | Báo ai; cấp và thu hồi tài khoản.
5. Lập danh sách kiểm tra trước giờ triển khai.

[I] Môi trường: nội dung người dùng ghi sau tên lệnh. docs/08 hoặc docs/09, docs/12-an-toan-du-lieu.md, hồ sơ công nghệ, cấu hình đóng gói trong repo.

[O] Hai tệp trên theo mẫu.

[C] Bí mật dùng chỗ điền <GIA_TRI>. Lệnh chưa chạy thử ghi "chưa chạy thử". Không tự triển khai.

Cuối cùng, liệt kê: (a) bước chưa thử; (b) thông tin cần bộ phận hạ tầng cung cấp; (c) các điểm chưa chắc chắn.
