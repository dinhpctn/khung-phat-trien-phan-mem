# Rà soát độc lập

> Trạng thái: CHỜ DUYỆT
> Phiên bản: 1.0
> Mức dữ liệu: 1

## 1. Dựng và kiểm thử từ mã sạch
| Lệnh | Kết quả |
|---|---|
| python -m unittest discover -s tests | 7/7 đạt |
| khung.py truy-vet | Không phát hiện điểm nào |
| khung.py bi-mat | Không phát hiện điểm nào |

## 2. Tiêu chí nghiệm thu
| AC | Test | Kết luận |
|---|---|---|
| AC-01 | test_AC01_binh_quan_gia_quyen | Đạt |
| AC-02 | test_AC02_thieu_don_vi, test_AC02_con_loi_khong_xuat_tong | Đạt |
| AC-03 | test_AC03_trung | Đạt |
| AC-04 | test_AC04_o_trong_am_chu | Đạt |
| AC-05 | test_AC05_ngoai_danh_sach | Đạt |
| AC-06 | test_AC06_sai_ky | Đạt |

## 3. Phát hiện
| # | Nhóm | Tệp:dòng | Phát hiện | Mức | Căn cứ | Quyết định | Lý do | Đã sửa |
|---|---|---|---|---|---|---|---|---|
| 1 | Tính đúng | src/kiem_tra.py, hàm so() | "1.000" được đọc thành 1, tổng sai 1000 lần mà không báo lỗi | Cao | BRule-03 bản 1.0 chưa quy định dấu phân cách nghìn | Chấp nhận | Đặc tả thiếu: sửa đặc tả trước (YC-01), sau đó sửa mã và bổ sung test | Rồi |
| 2 | Kiểm tra hợp lệ | src/kiem_tra.py, hàm main() | Tệp thiếu cột chỉ báo từng dòng không hợp lệ, không nêu tên cột thiếu | Thấp | Đặc tả không yêu cầu | Bác bỏ | Vẫn bị chặn, không ra số sai; ngoài phạm vi | Chưa |

## 4. Phần chưa rà được
Chưa thử với tệp do Excel lưu ở mã hóa khác UTF-8.
