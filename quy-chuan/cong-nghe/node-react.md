# Hồ sơ công nghệ: Node.js và React

## Phiên bản
Node.js bản LTS đang được hỗ trợ; React; TypeScript. Ghi phiên bản cụ thể khi khởi tạo dự án: [điền]. Khóa phiên bản bằng package-lock.json.

## Lệnh
| Việc | Lệnh |
|---|---|
| Cài phụ thuộc | `npm ci` |
| Build | `npm run build` |
| Toàn bộ test | `npm test` |
| Chạy thử | `npm run dev` |

Các lệnh `build`, `test`, `dev` phải được khai trong package.json ở HM-00.

## Cấu trúc
`src/may-chu/` điểm vào, xử lý, truy cập dữ liệu; `src/giao-dien/` màn hình, thành phần; `tests/`.

## Quy ước mã
- Bật strict trong TypeScript. Dữ liệu vào từ ngoài phải kiểm tra bằng lược đồ ở máy chủ.
- Quy tắc nghiệp vụ là hàm thuần, không phụ thuộc Express hay React.
- Khóa của dịch vụ ngoài chỉ ở máy chủ, không đưa vào gói giao diện.
- Truy vấn dùng tham số. Không chèn HTML từ dữ liệu người dùng.

## Nguồn dữ liệu Google Sheets, API ngoài
- Đọc qua một lớp riêng. Kiểm tra tên cột trước khi dùng; thiếu cột thì báo lỗi rõ.
- Ghi thời điểm dữ liệu được lấy và hiển thị cho người dùng.
- Mất kết nối: hiển thị số lần cuối kèm thời điểm, không hiển thị số 0.

## Bí mật
- Khóa dịch vụ (Google Sheets, API), mật khẩu CSDL: nhập bằng `tools/mat-khau.ps1`, máy chủ đọc bằng `ma-mau/docMatKhau.mjs` một lần khi khởi động, theo quy-chuan/08-mat-khau-tren-windows.md.
- Khóa Google dạng tệp JSON: chỉ nhập trường `private_key` trên một dòng (giữ nguyên ký hiệu xuống dòng \n, mã đổi lại khi đọc), rồi xóa tệp JSON gốc.
- Không dùng tệp .env chứa mật khẩu để rõ. Không đưa khóa vào gói giao diện.
- Mật khẩu người dùng: `crypto.scrypt` có salt ngẫu nhiên, so sánh bằng `crypto.timingSafeEqual`.
