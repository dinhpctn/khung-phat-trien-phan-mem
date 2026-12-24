# Hồ sơ công nghệ: Python xử lý số liệu

Dùng cho công cụ gộp, kiểm tra, đối soát tệp Excel, CSV; chạy trên máy cá nhân hoặc theo lịch.

## Phiên bản
Python 3.9 trở lên. Mức 1 ưu tiên thư viện chuẩn. Đọc ghi Excel: openpyxl. Dữ liệu lớn: pandas. Ghim phiên bản trong requirements.txt.

## Lệnh
| Việc | Lệnh |
|---|---|
| Cài phụ thuộc | `python -m pip install -r requirements.txt` |
| Toàn bộ test | `python -m unittest discover -s tests -v` |
| Chạy thử | `python src/<ten>.py <tham số>` |

## Cấu trúc
`src/` mã nguồn; `tests/` kiểm thử; `du-lieu-mau/` dữ liệu mô phỏng. Dữ liệu thật để trong `du-lieu-that/`, đã chặn khỏi Git và chặn AI đọc.

## Quy ước mã
- Tách ba phần: đọc, xử lý (hàm thuần), ghi. Test tập trung vào phần xử lý.
- Không sửa tệp nguồn. Kết quả ghi tệp mới.
- Tiền, sản lượng cần chính xác: Decimal, không dùng float để cộng tiền. Làm tròn một lần, ở bước cuối, theo quy tắc trong đặc tả.
- Mã định danh đọc dạng chuỗi, giữ số 0 đầu.
- Dòng lỗi không được lặng lẽ bỏ qua: đưa vào danh sách lỗi có tệp, dòng, lý do.
- Kết thúc in: số dòng đọc, số dòng dùng, số dòng lỗi. Có lỗi thì mã thoát khác 0.
- Tiếng Việt: UTF-8; CSV cho Excel ghi `utf-8-sig`. So khớp tên có dấu: chuẩn hóa NFC.

## Bí mật
- Mật khẩu, khóa: nhập bằng `tools/mat-khau.ps1`, đọc bằng `ma-mau/doc_mat_khau.py`, theo quy-chuan/08-mat-khau-tren-windows.md.
- Tác vụ chạy theo lịch: nhập mật khẩu dưới đúng tài khoản Windows chạy tác vụ.
- Mật khẩu người dùng: `hashlib.scrypt` có salt ngẫu nhiên, so sánh bằng `hmac.compare_digest`.
- Không dùng tệp .env chứa mật khẩu để rõ.

## Lỗi thường gặp
| Triệu chứng | Nguyên nhân | Xử lý |
|---|---|---|
| Số thành chuỗi | Dấu phân cách nghìn, khoảng trắng | Chuẩn hóa theo quy tắc trong đặc tả |
| Tên giống nhau nhưng không khớp | Khác dạng Unicode | unicodedata.normalize("NFC", s) |
| openpyxl đọc ô công thức ra None | Tệp chưa được Excel tính và lưu | Mở bằng Excel, lưu lại; hoặc tính lại trong mã |
