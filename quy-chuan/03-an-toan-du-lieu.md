# An toàn dữ liệu khi làm việc với AI

Nguyên tắc: tách dữ liệu nội bộ, dữ liệu khách hàng và tài liệu nhạy cảm khỏi công cụ AI công cộng. Chưa rõ mức thì xếp mức cao hơn.

| Mức | Ví dụ | AI công cộng | AI được đơn vị phê duyệt | RAG, fine-tune |
|---|---|---|---|---|
| 1 Công khai, mô phỏng | Văn bản đã công bố; dữ liệu giả lập; đặc tả đã bỏ tên hệ thống, số liệu, chi tiết nội bộ | Được | Được | Khi có trong sổ nguồn dữ liệu |
| 2 Nội bộ | Quy trình, đặc tả có chi tiết nội bộ, số liệu quản lý chưa công bố | Không | Được, trong phạm vi phê duyệt | Khi người có thẩm quyền duyệt bằng văn bản |
| 3 Hạn chế | Dữ liệu cá nhân, khách hàng, nhân sự, bí mật kinh doanh, tài liệu nhạy cảm | Không | Không qua bộ khung này | Chỉ khi người có thẩm quyền duyệt bằng văn bản, trên hệ thống được phép |
| 4 Bí mật | Bí mật nhà nước; mật khẩu, khóa truy cập, chuỗi kết nối | Không | Không | Không |

"AI công cộng" gồm mọi công cụ AI chưa có văn bản phê duyệt của đơn vị, kể cả tài khoản trả phí do cá nhân tự mua.

## Bộ khung thực hiện thế nào
1. `khung.json` khai `cong_cu_ai`: `cong_cong` (mặc định, đến mức 1) hoặc `duoc_phe_duyet` (đến mức 2).
2. Mỗi tài liệu có dòng `> Mức dữ liệu: 1`. Thiếu hoặc vượt mức thì cổng không đạt. Người duyệt cổng xác nhận mức.
3. Hook chặn Claude Code đọc tài liệu vượt mức và các thư mục du-lieu-that, du-lieu-noi-bo, du-lieu-khach-hang, secrets.
4. `dung_rag_finetune: true` thì cổng C4, C5 đòi docs/nguon-du-lieu-ai.md có người có thẩm quyền và văn bản.

## Khi chỉ có AI công cộng mà nghiệp vụ là nội bộ
Viết đặc tả ở dạng khái quát: "đơn vị A", "chỉ tiêu X", dữ liệu giả lập cùng cấu trúc. Giá trị thật, tên hệ thống, địa chỉ nằm ở tệp cấu hình ngoài repo, người điền khi cài đặt. Không khái quát được thì không dùng AI công cộng cho phần đó.

## Ẩn danh trước khi đưa vào
- Bỏ cột định danh (tên, địa chỉ, số điện thoại, mã khách hàng, số công tơ). Thay bằng mã giả không suy ngược được.
- Nhóm quá nhỏ (dưới 5 đối tượng) vẫn có thể nhận ra: gộp nhóm.
- Tệp Excel: kiểm tra trang ẩn, cột ẩn, bảng tổng hợp còn lưu dữ liệu gốc.
- Ảnh chụp màn hình, nhật ký lỗi: che địa chỉ máy chủ, tên người dùng.

## Mật khẩu: không nằm trong mã nguồn, lưu ở đâu cũng phải được bảo vệ
| Loại | Cách bảo vệ | Không chấp nhận |
|---|---|---|
| Mật khẩu người dùng đăng nhập | Băm một chiều có salt riêng: Argon2id, scrypt, bcrypt hoặc PBKDF2. Không ai xem lại được, chỉ đặt lại | Chữ rõ; mã hóa giải ngược được; MD5, SHA-1, SHA-256 thường |
| Mật khẩu CSDL, khóa API, chuỗi kết nối | Mã hóa bằng DPAPI của Windows, lưu bằng tools/mat-khau.ps1; hoặc hệ thống quản lý bí mật của đơn vị nếu có | Mã nguồn, appsettings.json, .env, dotnet user-secrets, biến môi trường đặt cố định |
| Khóa dùng để giải mã | Do hệ điều hành hoặc hệ thống quản lý bí mật giữ, tách khỏi dữ liệu đã mã hóa | Để cạnh tệp mã hóa, hoặc ghi trong mã nguồn |

- Đã mã hóa rồi vẫn không để trong mã nguồn. Base64 không phải là mã hóa.
- Người nhập mật khẩu trực tiếp vào kho; không gửi qua chat, thư điện tử, dòng lệnh.
- Mỗi môi trường một tài khoản riêng, quyền tối thiểu. Mật khẩu thật không dùng ở môi trường phát triển.
- Ưu tiên cách không cần mật khẩu: tài khoản dịch vụ, xác thực của hệ điều hành, khi hạ tầng cho phép.
- Mật khẩu từng nằm trong Git coi như đã lộ: đổi ngay, xóa dòng ở bản mới không đủ.

## Cách làm trên Windows
Xem quy-chuan/08-mat-khau-tren-windows.md: tài khoản chạy ứng dụng, nhập mật khẩu, IIS, đổi mật khẩu, phép thử nghiệm thu.

## Khi lỡ đưa bí mật vào AI hoặc repo
1. Đổi ngay mật khẩu hoặc khóa đó. Xóa tin nhắn hay xóa tệp không đủ.
2. Báo người phụ trách hệ thống.
3. Ghi vào docs/so-loi.md, bổ sung mẫu nhận diện vào tools/khung.py nếu công cụ không bắt được.
