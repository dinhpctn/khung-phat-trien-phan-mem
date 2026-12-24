# Mật khẩu của ứng dụng trên Windows

Môi trường chạy đã chốt là Windows. Mọi ứng dụng dùng chung một cách: người nhập mật khẩu bằng `tools/mat-khau.ps1`, Windows mã hóa (DPAPI), ứng dụng giải mã khi khởi động.

## Các bước khi triển khai
| # | Việc | Cách làm | Kết quả mong đợi |
|---|---|---|---|
| 1 | Chọn tài khoản chạy ứng dụng | Mỗi ứng dụng một tài khoản Windows riêng, quyền tối thiểu. Không dùng tài khoản quản trị, không dùng tài khoản cá nhân | Biết chính xác ứng dụng chạy bằng tài khoản nào |
| 2 | Mở cửa sổ lệnh bằng tài khoản đó | `runas /user:<MIEN>\<tai-khoan> powershell.exe` | `whoami` hiện đúng tài khoản |
| 3 | Nhập mật khẩu | `powershell -ExecutionPolicy Bypass -File tools\mat-khau.ps1 -Viec Luu -UngDung <MA> -Ten csdl` | "Đã mã hóa và lưu" |
| 4 | Kiểm tra | Như trên với `-Viec Kiem` | "Giải mã được bằng tài khoản ..." |
| 5 | Chạy ứng dụng bằng đúng tài khoản | Theo bảng dưới | Kết nối được CSDL |

## Theo cách chạy
| Cách chạy | Lưu ý |
|---|---|
| IIS | Application Pool dùng tài khoản riêng ở bước 1; Advanced Settings, Load User Profile = True, sau đó Recycle. Không dùng ApplicationPoolIdentity vì không mở cửa sổ lệnh bằng tài khoản này để nhập mật khẩu được |
| Windows Service | Mục Log On chọn đúng tài khoản ở bước 1 |
| Task Scheduler | Chạy bằng đúng tài khoản ở bước 1, chọn chạy cả khi không đăng nhập. Không chọn "Do not store password" |
| Máy cá nhân (mức 1) | Người dùng tự nhập bằng tài khoản của mình |

## Phải nhập lại mật khẩu khi
- Chuyển máy chủ, cài lại Windows, đổi tài khoản chạy ứng dụng.
- Quản trị viên đặt lại mật khẩu của tài khoản Windows đó.
- Đổi mật khẩu CSDL: nhập lại rồi khởi động lại ứng dụng.

Tệp mã hóa không thay cho bản lưu mật khẩu. Người giữ mật khẩu gốc ghi trong 14-van-hanh.md.

## Phép thử ở cổng C7, C8
| # | Thử | Đạt khi |
|---|---|---|
| 1 | Tìm mật khẩu thật trong mã nguồn, thư mục cài đặt, nhật ký ứng dụng | Không thấy |
| 2 | Chép tệp .dpapi sang tài khoản khác, chạy `-Viec Kiem` | Không giải mã được |
| 3 | Đổi tên tệp .dpapi, khởi động ứng dụng | Ứng dụng dừng, báo lỗi rõ, không lộ mật khẩu |
| 4 | Nhập sai mật khẩu CSDL | Thông báo chung cho người dùng, chi tiết chỉ ở nhật ký, không kèm chuỗi kết nối |

## Giới hạn
- Người chiếm được chính tài khoản chạy ứng dụng, hoặc quyền quản trị máy, vẫn có thể lấy mật khẩu. Vì vậy tài khoản CSDL phải có quyền tối thiểu.
- Mật khẩu tồn tại trong bộ nhớ khi ứng dụng chạy.

## Mã mẫu đọc mật khẩu
`cong-nghe/ma-mau/`: `DocMatKhau.cs` (.NET), `doc_mat_khau.py` (Python), `docMatKhau.mjs` (Node.js).
Đã thử logic bằng PowerShell 7 ngoài Windows. Mã hóa DPAPI phải được thử trên máy Windows trước khi dùng thật.
