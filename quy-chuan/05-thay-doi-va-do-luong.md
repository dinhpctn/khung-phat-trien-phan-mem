# Quản lý thay đổi và đo lường

## Thay đổi
| Cỡ | Ví dụ | Đường đi |
|---|---|---|
| Nhỏ | Sửa chữ, căn chỉnh, thêm cột hiển thị | Sửa tài liệu nguồn → HM → test → commit |
| Vừa | Đổi quy tắc, thêm màn hình | Bảng tác động → duyệt → sửa tài liệu → duyệt lại cổng liên quan → HM |
| Lớn | Đổi cấu trúc dữ liệu, phân quyền, tích hợp | Như cỡ Vừa, thêm 12-an-toan, script nâng cấp và quay lui, thử trên bản sao dữ liệu |
| Khẩn | Đang ngừng dịch vụ hoặc ra số sai | Sửa trước có người thứ hai xem; bổ sung tài liệu, test trong 2 ngày làm việc |

Sửa tài liệu đã duyệt làm cổng đó "mất hiệu lực" và khóa ghi mã nguồn cho đến khi duyệt lại.
Quy tắc, công thức mới có ngày hiệu lực: giữ cách tính cũ cho kỳ trước, không ghi đè.

## Đo lường
Lấy từ sổ có sẵn, không lập thêm báo cáo.

| Chỉ số | Cách tính | Dùng để |
|---|---|---|
| Tỷ lệ lượt AI được chấp nhận | Số lượt Chấp nhận / tổng lượt trong prompt-log | Câu lệnh nào cần sửa |
| Lỗi do đặc tả | Số lỗi loại "Đặc tả thiếu" / tổng lỗi trong so-loi | Giai đoạn 1–2 làm đã đủ chưa |
| Thay đổi sau C5 | Số YC cỡ Vừa, Lớn sau ngày duyệt C5 | Khảo sát có sót không |
| Lỗi lọt sau nghiệm thu | Số lỗi sau ngày duyệt C8 | Giai đoạn 7 có thực chất không |
| Lỗi tái diễn | Số lỗi trùng nguyên nhân gốc | Test chặn tái diễn có được viết không |

Lỗi lặp lần thứ hai: sửa bộ khung (câu lệnh, mẫu, quy tắc, hook), không chỉ sửa sản phẩm.
