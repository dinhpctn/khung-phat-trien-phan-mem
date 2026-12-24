# Phân mức quản lý

Lấy theo tiêu chí ở **mức cao nhất**. Một tiêu chí ở mức 3 thì cả dự án là mức 3.
Ngưỡng đã được thống nhất áp dụng cho bộ khung từ ngày 23/12/2026.

| Tiêu chí | Mức 1 · Công cụ nhỏ | Mức 2 · Ứng dụng nhóm, phòng | Mức 3 · Ứng dụng toàn đơn vị |
|---|---|---|---|
| Người dùng | Người làm và một vài đồng nghiệp | Một phòng hoặc một nhóm đơn vị | Nhiều phòng, nhiều đơn vị, hoặc người ngoài |
| Dữ liệu | Công khai hoặc nội bộ thông thường | Nội bộ cần giới hạn người xem | Dữ liệu cá nhân, khách hàng, hoặc bí mật kinh doanh |
| Hậu quả khi sai | Làm lại được ngay | Sai báo cáo nội bộ, phải đính chính | Ảnh hưởng tiền, quyền lợi khách hàng, báo cáo cấp trên |
| Ghi và tích hợp | Chỉ đọc tệp, xuất tệp | Có CSDL riêng, nhiều người ghi | Đọc hoặc ghi vào hệ thống khác |
| Thời gian dùng | Dùng một vài lần | Dùng thường xuyên | Quy trình phụ thuộc vào ứng dụng |

## Bộ tài liệu theo mức

| Cổng | Mức 1 | Mức 2 | Mức 3 |
|---|---|---|---|
| C0 Khởi tạo | 00 | 00 | 00 |
| C1 Khảo sát | gộp vào C2 | gộp vào C2 | khao-sat-nhu-cau, 01 |
| C2 Đặc tả | dac-ta-gon | khao-sat-nhu-cau, 02, 03, 04, nghiem-thu | 02, 03, 04, 05, nghiem-thu |
| C3 Giao diện | – | 10 | 10 |
| C4 Thiết kế | – | 06, 09, 12 | 06, 07, 08, 09, 12 |
| C5 Kế hoạch | ke-hoach-trien-khai | 11, ke-hoach-trien-khai | 11, ke-hoach-trien-khai |
| C6 Xây dựng xong | gộp vào C7 | gộp vào C7 | mọi HM hoàn thành, mọi AC có test |
| C7 Kiểm chứng | review | review, doi-soat | review, doi-soat |
| C8 Nghiệm thu | – | 13, 14, bien-ban | 13, 14, bien-ban |

Danh mục máy đọc: `cong.json`. Tài liệu không áp dụng khai trong `khung.json`, mục `bo_tai_lieu`, bắt buộc có lý do.

## Nâng mức giữa chừng
Dấu hiệu: thêm người dùng ngoài phòng, bắt đầu lưu dữ liệu khách hàng, nối với hệ thống khác, có người dùng kết quả để báo cáo lên trên.
Khi đó đổi `muc` trong `khung.json`, chạy `python tools/khung.py` để thấy tài liệu còn thiếu, bổ sung rồi mới mở rộng.
