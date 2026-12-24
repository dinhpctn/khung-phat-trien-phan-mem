# Hệ mã và truy vết

| Mã | Nghĩa | Cấp tại | Phải được nhắc lại ở |
|---|---|---|---|
| NC-xx | Nhu cầu người dùng | khao-sat-nhu-cau | 02 (mức 2), 01 (mức 3) |
| BR-xx | Yêu cầu nghiệp vụ | 01 | 02 |
| FR-xx, NFR-xx | Yêu cầu chức năng, phi chức năng | 02 | FR ở 03; NFR ở 08 |
| F-xx | Chức năng | 03 | 04, 09, kế hoạch |
| BRule-xx | Quy tắc nghiệp vụ | 03 | 09, 11 |
| ERR-xx | Thông báo | 03 | 09, 10 |
| UC-xx | Use case | 04 | nghiem-thu, 05 |
| US-xx | Story | 05 | kế hoạch |
| MH-xx | Màn hình | 10 | kế hoạch, ui/ |
| AC-xx | Tiêu chí nghiệm thu | nghiem-thu | 11, mã test |
| TC-xx | Trường hợp kiểm thử | 11 | – |
| NG-xx | Nguy cơ an toàn | 12 | – |
| HM-xx | Hạng mục triển khai | kế hoạch | commit |
| YC-xx, LOI-xx | Yêu cầu thay đổi, lỗi | sổ | commit |

Quy tắc:
1. Mã được coi là đã cấp khi đứng ở ô đầu dòng bảng hoặc đầu tiêu đề mục trong tệp ở cột "Cấp tại".
2. Mỗi mã cấp một lần, không đổi nghĩa. Bỏ thì ghi "Hủy" vào một ô của dòng đó.
3. Viết đủ từng mã, không viết khoảng "F-01 đến F-05": công cụ không đọc được.
4. Test tự động chứa mã AC trong tên hoặc chú thích, dạng AC-01, AC_01 hoặc AC01.
5. Commit dẫn mã: `feat(HM-02): ...`, `fix(LOI-04): ...`, `docs(03): ...`.

Công cụ chỉ kiểm tra mã có được nhắc tới. Nội dung có đúng hay không do người duyệt và tác tử `doi-chieu-dac-ta` kiểm tra.
