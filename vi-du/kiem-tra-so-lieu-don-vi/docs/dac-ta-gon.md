# Đặc tả gọn (mức 1)

> Trạng thái: CHỜ DUYỆT
> Phiên bản: 1.1
> Mức dữ liệu: 1

## 1. Mục đích
Kiểm tra bộ tệp số liệu tháng của các đơn vị; khi không còn lỗi thì tính tổng và giá bán bình quân.

## 2. Đầu vào, đầu ra
| Tên | Vào/Ra | Cấu trúc | Đơn vị tính |
|---|---|---|---|
| danh-sach-don-vi.csv | Vào | ma_don_vi, ten | – |
| Các tệp CSV số liệu trong một thư mục | Vào | ma_don_vi, ky (YYYY-MM), san_luong, doanh_thu | kWh; đồng |
| Danh sách lỗi | Ra | tệp, dòng, lý do | – |
| Tổng hợp | Ra | tổng sản lượng, tổng doanh thu, giá bình quân | kWh; đồng; đồng/kWh |

## 3. Chức năng
| Mã | Chức năng |
|---|---|
| F-01 | Đọc và kiểm tra các tệp số liệu của một kỳ |
| F-02 | Tính tổng hợp khi không còn lỗi |

## 4. Quy tắc
| Mã | Quy tắc | Áp dụng cho |
|---|---|---|
| BRule-01 | Mỗi đơn vị trong danh sách có đúng một dòng số liệu của kỳ. Thiếu báo "Thiếu số liệu của đơn vị"; trùng báo "Trùng đơn vị" | F-01 |
| BRule-02 | Mã đơn vị ngoài danh sách báo "Đơn vị không có trong danh sách" | F-01 |
| BRule-03 | Sản lượng, doanh thu là số nguyên không âm, chỉ gồm chữ số, không có dấu phân cách nghìn ("1.000" bị từ chối vì có thể hiểu là 1 hoặc 1000). Ô trống không được hiểu là 0, báo "Số liệu không hợp lệ" | F-01 |
| BRule-04 | Dòng khác kỳ đang kiểm tra báo "Sai kỳ" | F-01 |
| BRule-05 | Giá bình quân = tổng doanh thu / tổng sản lượng, làm tròn 2 chữ số, nửa lên. Không lấy trung bình của giá từng đơn vị. Tổng sản lượng bằng 0 thì không tính | F-02 |
| BRule-06 | Còn lỗi thì không xuất số tổng hợp | F-02 |

## 5. Tiêu chí nghiệm thu
| Mã | Cho | Khi | Thì | Chức năng |
|---|---|---|---|---|
| AC-01 | DV01: 1000 kWh, 2.000.000 đồng; DV02: 3000 kWh, 5.400.000 đồng | chạy kỳ 2026-11 | không lỗi; tổng 4000 kWh, 7.400.000 đồng; bình quân 1850,00 đồng/kWh (trung bình hai giá đơn vị là 1900, không dùng) | F-02 |
| AC-02 | Danh sách có DV01, DV02, chỉ DV01 gửi | chạy | báo "Thiếu số liệu của đơn vị DV02", không xuất tổng | F-01 |
| AC-03 | DV01 có 2 dòng | chạy | báo "Trùng đơn vị DV01" kèm tệp, dòng | F-01 |
| AC-04 | Sản lượng của DV02 để trống, hoặc âm, hoặc là chữ, hoặc "1.000" | chạy | báo "Số liệu không hợp lệ" kèm tệp, dòng; không coi là 0 | F-01 |
| AC-05 | Có dòng của DV99 ngoài danh sách | chạy | báo "Đơn vị không có trong danh sách DV99" | F-01 |
| AC-06 | Có dòng kỳ 2026-10 khi kiểm tra kỳ 2026-11 | chạy | báo "Sai kỳ" kèm tệp, dòng | F-01 |

## 6. Tài khoản, mật khẩu
Không dùng.

## 7. Không làm
Không sửa tệp nguồn, không gửi thư nhắc đơn vị, không so sánh cùng kỳ.

## Lịch sử thay đổi
| Phiên bản | Ngày | Người | Nội dung |
|---|---|---|---|
| 1.0 | 2026-12-22 | Mô phỏng | Bản trình duyệt |
| 1.1 | 2026-12-22 | Mô phỏng | YC-01: từ chối số có dấu phân cách nghìn (BRule-03, AC-04) |
