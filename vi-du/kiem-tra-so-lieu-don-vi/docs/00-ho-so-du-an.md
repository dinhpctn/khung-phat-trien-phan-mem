# Hồ sơ dự án

> Trạng thái: CHỜ DUYỆT
> Phiên bản: 1.0
> Mức dữ liệu: 1
> Ví dụ minh họa của bộ khung. Đơn vị, số liệu, người duyệt đều là mô phỏng.

## 1. Tóm tắt
| Mục | Nội dung |
|---|---|
| Tên ứng dụng | Kiểm tra số liệu đơn vị gửi về |
| Mã ứng dụng | KTSL |
| Đơn vị sử dụng | Bộ phận tổng hợp báo cáo |
| Người vận hành sau này | Chuyên viên tổng hợp |

## 2. Vấn đề và kết quả cần đạt
Số liệu tháng do nhiều đơn vị gửi bằng tệp CSV. Thiếu đơn vị, trùng dòng, ô trống chỉ được phát hiện sau khi đã cộng tổng.
Kết quả cần đạt: phát hiện toàn bộ lỗi trước khi cộng tổng; chỉ ra tệp, dòng, lý do.

## 3. Phương án đã cân nhắc
| Phương án | Ưu điểm | Hạn chế | Chọn |
|---|---|---|---|
| Bảng tính có công thức kiểm tra | Không phải viết mã | Phải dán tay từng tệp mỗi tháng | Không |
| Công cụ dòng lệnh Python | Chạy lại được, có kiểm thử | Máy phải có Python | Có |

## 4. Phân mức quản lý
| Tiêu chí | Thực tế | Mức |
|---|---|---|
| Người dùng | Người làm báo cáo và đồng nghiệp cùng bộ phận | 1 |
| Dữ liệu | Số tổng hợp theo đơn vị, không có dữ liệu khách hàng | 1 |
| Hậu quả khi sai | Người dùng còn soát lại trước khi báo cáo, chạy lại được ngay | 1 |
| Ghi và tích hợp | Chỉ đọc tệp, xuất kết quả ra màn hình | 1 |
| Thời gian dùng | Mỗi tháng một lần, có thể làm tay thay thế | 1 |

**Mức của dự án: 1**

## 5. Công nghệ
Hồ sơ công nghệ: quy-chuan/cong-nghe/python-xu-ly-so-lieu.md. Chỉ dùng thư viện chuẩn.

## Lịch sử thay đổi
| Phiên bản | Ngày | Người | Nội dung |
|---|---|---|---|
| 1.0 | 2026-12-22 | Mô phỏng | Bản trình duyệt |
