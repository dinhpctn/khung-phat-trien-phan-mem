# Kế hoạch triển khai

> Trạng thái: CHỜ DUYỆT
> Phiên bản: 1.0
> Mức dữ liệu: 1

## 1. Mâu thuẫn tài liệu đã chốt
Không có.

## 2. Hạng mục
| Mã | Tên | F, AC | Phụ thuộc | Trạng thái |
|---|---|---|---|---|
| HM-01 | Đọc và kiểm tra số liệu | F-01, AC-02, AC-03, AC-04, AC-05, AC-06 | Không | Hoàn thành |
| HM-02 | Tổng hợp, giao diện dòng lệnh | F-02, AC-01 | HM-01 | Hoàn thành |

## 3. Chi tiết
### HM-01 Đọc và kiểm tra số liệu
- Tệp: src/kiem_tra.py, tests/test_kiem_tra.py
- Người tự kiểm tra: sửa một ô trong du-lieu-mau thành trống, chạy lại, thấy đúng tệp và dòng.
### HM-02 Tổng hợp, giao diện dòng lệnh
- Tệp: như trên
- Người tự kiểm tra: chạy với du-lieu-mau, đối chiếu tổng bằng bảng tính.
