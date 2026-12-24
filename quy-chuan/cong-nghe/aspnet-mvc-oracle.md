# Hồ sơ công nghệ: ASP.NET Core MVC và Oracle

Rút từ tài liệu thực hành ứng dụng Quản lý tài sản văn phòng (12/2026).

## Phiên bản
| Thành phần | Phiên bản |
|---|---|
| .NET SDK, ASP.NET Core MVC | 10 |
| EF Core, Oracle.EntityFrameworkCore | 10, cùng phiên bản chính với .NET |
| Oracle | Oracle AI Database Free, PDB FREEPDB1, schema riêng |
| Kiểm thử | xUnit |

## Lệnh
| Việc | Lệnh |
|---|---|
| Cài phụ thuộc | `dotnet restore` |
| Build | `dotnet build` · bản phát hành: `dotnet build -c Release` |
| Toàn bộ test | `dotnet test` |
| Chạy thử | `dotnet run --project <TenDuAn>` |
| Đóng gói | `dotnet publish <TenDuAn> -c Release -o ./publish` |
| Chạy bản đóng gói | `.\<TenDuAn>.exe --urls "http://localhost:5000"` (tham số là `--urls`) |

## Cấu trúc
`src/<TenDuAn>/` gồm Controllers, Services, Data, Models, Views, wwwroot; `tests/<TenDuAn>.Tests/`; `db/`. Dự án đặt tên thư mục khác thì sửa `ma_nguon`, `thu_muc_test` trong khung.json.

## Quy ước mã
- Controller → Service → AppDbContext. Controller không gọi AppDbContext. Không bọc EF Core bằng Repository chung.
- Quy tắc nghiệp vụ tách thành hàm thuần trong Service. Truy cập CSDL dùng async.
- POST có `[ValidateAntiForgeryToken]`, theo mẫu Post–Redirect–Get. Phân quyền bằng `[Authorize]`.
- Tiền dùng `decimal`. Trạng thái dùng enum, ánh xạ sang mã VARCHAR2.
- Đăng nhập khi chưa có quy định khác: cookie authentication, băm mật khẩu bằng PasswordHasher.
- Chuyển bản mẫu ui/ thành Razor View: giữ cấu trúc, lớp CSS, nhãn; đầu trang và menu lấy từ `_Layout.cshtml`.

## Quy ước CSDL
- Tên bảng, cột tiếng Anh, chữ hoa, gạch dưới, bảng số ít, tối đa 30 ký tự.
- Khóa chính `<BẢNG>_ID NUMBER GENERATED ALWAYS AS IDENTITY`; mã nghiệp vụ là cột riêng, UNIQUE.
- Tiền NUMBER(15); ngày DATE; thời điểm TIMESTAMP; cờ NUMBER(1) CHECK IN (0,1); trạng thái VARCHAR2 + CHECK.
- Tên ràng buộc: PK_, FK_<CON>_<CHA>, UK_<BẢNG>_<CỘT>, CK_<BẢNG>_<CỘT>.
- Dữ liệu chính xóa mềm IS_DELETED. Không ON DELETE CASCADE với dữ liệu có lịch sử.
- Không dùng EF Migrations, EnsureCreated. Thay đổi bằng script đánh số trong db/, người chạy.

## Bí mật
Tài liệu gốc dùng `dotnet user-secrets` và biến môi trường. Hai cách này giữ mật khẩu ngoài mã nguồn nhưng lưu chữ rõ, chưa đạt yêu cầu mã hóa.

- Mật khẩu CSDL: nhập bằng `tools/mat-khau.ps1`, đọc bằng `ma-mau/DocMatKhau.cs`, theo quy-chuan/08-mat-khau-tren-windows.md.
- appsettings.json chỉ ghi `User Id` và `Data Source`, không có `Password`. Mật khẩu ghép vào bằng `OracleConnectionStringBuilder` khi khởi động.
- IIS: tài khoản riêng cho Application Pool, Load User Profile = True.
- Mật khẩu người dùng: `PasswordHasher<TUser>`, băm có salt.
- `user-secrets` chỉ dùng cho CSDL phát triển chứa dữ liệu mô phỏng, tài khoản không dùng ở nơi khác, khi người phụ trách an toàn thông tin đồng ý.

## Không dùng khi chưa có yêu cầu
Dịch vụ nhỏ, hàng đợi, bộ đệm phân tán, CQRS/MediatR, điều phối container, CDN.

## Lỗi thường gặp
| Triệu chứng | Nguyên nhân | Xử lý |
|---|---|---|
| ORA-12541, TNS-12541 | Listener chưa chạy | Kiểm tra dịch vụ Oracle, cổng |
| ORA-01017 | Sai tài khoản | Nhập lại mật khẩu vào kho mã hóa, không dán vào AI |
| ORA-00942, ORA-00904 | Sai tên bảng, cột hoặc schema | Đối chiếu db/01_schema.sql |
| ORA-00001 | Trùng khóa | Kiểm tra trước ở Service, đổi thành thông báo ERR |
| Báo cáo lệch số bản ghi | Đếm cả bản ghi đã xóa mềm, hoặc đếm lượt thay vì đếm đối tượng | Lọc IS_DELETED, dùng COUNT(DISTINCT) |
| CSV mở bằng Excel lỗi dấu | Thiếu BOM | Ghi UTF-8 có BOM |
