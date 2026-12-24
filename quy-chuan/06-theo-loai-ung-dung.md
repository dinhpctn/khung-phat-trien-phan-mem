# Áp dụng theo loại ứng dụng

Quy trình và cổng không đổi. Phần thay đổi là tài liệu bỏ qua và chỗ phải làm kỹ.

| Loại ứng dụng | Tài liệu thường bỏ (ghi lý do trong khung.json) | Phải làm kỹ | Kiểm chứng quyết định |
|---|---|---|---|
| Web nghiệp vụ có CSDL | Không bỏ | 03, 06, 10, 12 | Test từ AC, phân quyền từng điểm vào |
| Công cụ xử lý, đối soát số liệu | 10; 06 nếu chỉ đọc tệp | Quy tắc tính, làm tròn, dữ liệu lỗi trong 03 | Đối soát với cách tính độc lập |
| Dashboard, báo cáo | 04 rút gọn, 09 phần ghi dữ liệu | Định nghĩa chỉ tiêu, nguồn, thời điểm dữ liệu | Khớp SQL ở 3 lát cắt; làm mới dữ liệu |
| Tự động hóa, chạy theo lịch | 10 | Chạy lại không ghi trùng, cảnh báo khi hỏng, nhật ký | Chạy 2 lần cho cùng kết quả; ngắt giữa chừng |
| Tích hợp, API | 10 | 07, 12, hợp đồng dữ liệu hai bên | Thử khi bên kia chậm, lỗi, trả thiếu |
| Ứng dụng có gọi mô hình AI | Không bỏ | Dữ liệu gửi đi, cách xử lý khi AI trả sai, người duyệt | Bộ câu hỏi mẫu có đáp án, chạy lại khi đổi mô hình |
| Nâng cấp, thay thế hệ thống cũ | Theo loại tương ứng | hien-trang.md, chuyển dữ liệu | Bộ đối chứng: mới và cũ cho cùng kết quả |
