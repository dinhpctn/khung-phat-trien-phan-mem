# Hướng dẫn thực hiện, ứng dụng mức 3

Mỗi bước có đủ: làm gì, câu lệnh, thế nào là đạt, chưa đạt thì làm gì, đạt rồi chuyển bước nào.
Ví dụ dùng mã KTSL, thư mục C:\DuAn\KTSL: thay bằng của mình. Lệnh /gd… dán vào khung chat Claude Code trong VS Code hoặc Antigravity. Dùng Claude chat thì lấy câu đầy đủ trong prompt-chat/.

## Bảng đi nhanh

| Bước | Làm gì | Câu lệnh | Đạt khi | Đạt thì sang |
|---|---|---|---|---|
| 1 | Cài Git, Python, VS Code và tiện ích Claude Code | Lệnh Terminal | Ba lệnh kiểm tra đều hiện số phiên bản; Python từ 3.9. | 2 |
| 2 | Đặt chế độ hỏi trước cho Claude Code | Đoạn cấu hình để dán | Mở hội thoại mới, ô chế độ dưới khung chat hiện Manual. | 3 |
| 3 | Cài Antigravity (nếu dùng) | Người làm | Mở được một thư mục và khung chat của tác tử. | 4 |
| 4 | Giải nén bộ khung và tự kiểm | Lệnh Terminal | 12 dòng ĐẠT, trong đó 4 dòng của Antigravity. | 5 |
| 5 | Chép bộ khung thành dự án mới | Lệnh Terminal | Danh sách có .agents, .claude, .githooks, .vscode, AGENTS.md, CLAUDE.md, khung.json, docs, mau, quy-chuan, tools. | 6 |
| 6 | Thử lớp chặn trong VS Code | Câu lệnh điền sẵn trong bước | Claude báo bị chặn: "Chưa được ghi mã nguồn: cổng C0 … chưa duyệt". | 7 |
| 7 | Thử lớp chặn trong Antigravity (nếu dùng) | Câu lệnh điền sẵn trong bước | Antigravity báo bị chặn với cùng nội dung như Claude Code. | 8 |
| 8 | Nếu đang thay thế tệp Excel hoặc phần mềm cũ: khảo sát hiện trạng | /gd0-hien-trang | Mỗi quy tắc có vị trí tệp:dòng hoặc trang tính!ô. | 9 |
| 9 | Lập hồ sơ dự án, phân mức quản lý 1–3 và chọn bộ tài liệu cần làm | /gd0-khoi-tao | AI hỏi trước rồi mới viết; docs/00-ho-so-du-an.md có phương án không viết phần mềm. | 10 |
| 10 | Khai cấu hình dự án | Câu lệnh điền sẵn trong bước | Dòng đầu kết quả là "KTSL · mức 3". | 11 |
| 11 | Cổng C0: khởi tạo | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C0 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 12 |
| 12 | Soạn câu hỏi phỏng vấn và tổng hợp ghi chép thành tài liệu khảo sát nhu cầu | /gd1-khao-sat | Mỗi NC-xx có tiêu chí hoàn thành và nguồn. | 13 |
| 13 | Viết yêu cầu nghiệp vụ 01-brd.md | /gd1-brd | Mỗi mục tiêu có cách đo. | 14 |
| 14 | Cổng C1: khảo sát | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C1 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 15 |
| 15 | Viết đặc tả yêu cầu phần mềm 02-srs.md | /gd2-srs | Mỗi yêu cầu một câu, có mức đo. | 16 |
| 16 | Viết đặc tả chức năng 03-frd.md | /gd2-frd | Mỗi thông báo ERR-xx đúng nguyên văn muốn hiển thị. | 17 |
| 17 | Viết use case và sơ đồ hoạt động 04-use-cases.md | /gd2-use-case | Mỗi UC có tối thiểu 2 luồng ngoại lệ. | 18 |
| 18 | Tách use case thành danh sách công việc 05-user-stories.md | /gd2-user-story | Mỗi story xong được trong 1–2 ngày. | 19 |
| 19 | Viết tiêu chí nghiệm thu Cho – Khi – Thì nghiem-thu.md | /gd2-nghiem-thu | Mỗi UC có một AC đạt và một AC bị từ chối. | 20 |
| 20 | Cổng C2: đặc tả | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C2 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 21 |
| 21 | Đặc tả màn hình 10-ui-ux.md, làm theo lượt | /gd3-giao-dien | Lượt 1 dừng sau danh sách màn hình. Đồng ý rồi mới gửi lượt 2 với nhóm màn hình. | 22 |
| 22 | Dựng bản mẫu HTML bấm thử được trong ui/ | /gd3-ban-mau | Mở ui/index.html bằng trình duyệt, bấm thử mọi trạng thái. | 23 |
| 23 | Cổng C3: giao diện | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C3 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 24 |
| 24 | Thiết kế mô hình dữ liệu 06-erd.md | /gd4-du-lieu | Không có bảng, cột ngoài đặc tả. | 25 |
| 25 | Vẽ sơ đồ luồng dữ liệu 07-data-flow.md | /gd4-luong-du-lieu | Tên kho dữ liệu trùng tên bảng. | 26 |
| 26 | Thiết kế tổng thể và quyết định kiến trúc 08-high-level-design.md | /gd4-kien-truc | Mỗi quyết định có phương án đã cân nhắc. | 27 |
| 27 | Viết thiết kế chi tiết 09-detailed-design.md để sinh mã | /gd4-thiet-ke-chi-tiet | Mọi F-xx có hàm, mọi BRule-xx có nơi bảo đảm. | 28 |
| 28 | Phân loại dữ liệu, phân quyền, rủi ro an toàn 12-an-toan-du-lieu.md | /gd4-an-toan | Mật khẩu có cách bảo vệ và nơi giữ khóa. | 29 |
| 29 | Viết script tạo bảng, dữ liệu mô phỏng, kiểm tra chất lượng trong db/ | /gd4-csdl | Người tự chạy script trên CSDL phát triển, chạy lại lần hai không lỗi. | 30 |
| 30 | Cổng C4: thiết kế | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C4 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 31 |
| 31 | Thiết kế trường hợp kiểm thử 11-test-cases.md trước khi viết mã | /gd5-kiem-thu | Mỗi AC có TC. | 32 |
| 32 | Lập kế hoạch triển khai theo hạng mục và hoàn thiện CLAUDE.md | /gd5-ke-hoach | Mọi F, AC thuộc một hạng mục; docs/ke-hoach-trien-khai.md đã lưu. | 33 |
| 33 | Cổng C5: kế hoạch | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C5 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 34 |
| 34 | Triển khai một hạng mục: test trước, mã sau, build và test đạt | /gd6-hang-muc | Test chưa đạt trước, đạt sau. | Lặp lại, hết thì 35 |
| 35 | Cổng C6: hoàn thành xây dựng | Lệnh Terminal | Kiểm tra báo "Cổng C6 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 36 |
| 36 | Rà soát độc lập toàn bộ mã trước nghiệm thu, chỉ nêu phát hiện | /gd7-ra-soat | docs/review.md có bảng phát hiện, mỗi phát hiện có tệp:dòng và cách tái hiện. | 37 |
| 37 | Người thẩm định phát hiện, rồi cho sửa | Câu lệnh điền sẵn trong bước | Mọi dòng có Quyết định và Lý do. | 38 |
| 38 | Đối soát số liệu ứng dụng với nguồn độc lập doi-soat.md | /gd7-doi-soat | Cách tính độc lập không dùng lại mã ứng dụng. | 39 |
| 39 | Chạy các trường hợp kiểm thử tay | Người làm | Không còn ô Kết quả trống ở dòng "Tay". | 40 |
| 40 | Cổng C7: kiểm chứng | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C7 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 41 |
| 41 | Viết hướng dẫn triển khai và vận hành 13-deployment.md, 14-van-hanh.md | /gd8-trien-khai | Mỗi lệnh ghi đã chạy thử hay chưa. | 42 |
| 42 | Chuẩn bị máy chủ | Lệnh Terminal | Danh sách có Microsoft.AspNetCore.App đúng phiên bản của ứng dụng. | 43 |
| 43 | Sao lưu và chạy script CSDL | Lệnh Terminal | Đã thử khôi phục bản sao lưu ít nhất một lần. | 44 |
| 44 | Đóng gói và chép lên máy chủ | Lệnh Terminal | Test đạt toàn bộ. | 45 |
| 45 | Nhập mật khẩu CSDL dạng mã hóa | Lệnh Terminal | whoami đúng tài khoản ứng dụng. | 46 |
| 46 | Tạo trang trên IIS và khởi động | Lệnh Terminal | Giá trị loadUserProfile là True. | 47 |
| 47 | Kiểm tra sau cài đặt, sẵn sàng quay lui | Người làm | Mọi thao tác đúng kết quả mong đợi. | 48 |
| 48 | Soạn kịch bản trình diễn, biên bản nghiệm thu, hướng dẫn người dùng | /gd8-ban-giao | Chỉ AC đã chạy mới ghi Đạt. | 49 |
| 49 | Người dùng nghiệm thu | Người làm | Biên bản có kết quả từng AC, tồn tại, hạn xử lý, kết luận. | 50 |
| 50 | Cổng C8: nghiệm thu | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C8 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | Xem bước |
| 51 | Khi có lỗi | /gd6-sua-loi | Có test tái hiện lỗi. | Xem bước |
| 52 | Khi có yêu cầu thay đổi | /gd9-thay-doi | Bảng tác động đủ tài liệu, mã, test, dữ liệu cũ. | Xem bước |
| 53 | Cuối dự án hoặc cuối quý: rút kinh nghiệm | /gd9-tong-ket | Số liệu lấy từ sổ. | Xem bước |

## A. Chuẩn bị máy (làm một lần)

### Bước 1. Cài Git, Python, VS Code và tiện ích Claude Code

**Làm gì**

- Mở PowerShell. Máy cơ quan chặn cài đặt thì nhờ bộ phận CNTT.
- Cài xong, đóng cửa sổ, mở cửa sổ mới rồi chạy phần thứ hai.

**Câu lệnh**

PowerShell:
```text
winget install Git.Git
winget install Python.Python.3.13
winget install Microsoft.VisualStudioCode
```

PowerShell · cửa sổ mới:
```text
git --version
python --version
code --version
code --install-extension anthropic.claude-code
git config --global user.name "Ho Ten"
git config --global user.email "email@don-vi"
```

**Đạt khi**

- Ba lệnh kiểm tra đều hiện số phiên bản; Python từ 3.9.
- Trong VS Code, bấm biểu tượng Claude, đăng nhập được. Gói miễn phí không dùng được Claude Code.

**Chưa đạt thì**

- Gõ python mở Microsoft Store: Settings › Apps › App execution aliases, tắt python.exe và python3.exe, mở lại PowerShell.
- Không nhận lệnh code: Mở VS Code, vào Extensions (Ctrl+Shift+X), tìm Claude Code, kiểm tra nhà phát hành là Anthropic rồi cài.

**Đạt rồi, chuyển sang**

Bước 2: Đặt chế độ hỏi trước cho Claude Code. Câu lệnh: Đoạn cấu hình để dán

### Bước 2. Đặt chế độ hỏi trước cho Claude Code

**Làm gì**

- Tiện ích bản mới mặc định bắt đầu ở chế độ Auto. Mở VS Code, Ctrl+Shift+P, chọn "Preferences: Open User Settings (JSON)", thêm ba dòng dưới đây vào trong cặp ngoặc nhọn. Phải đặt ở User Settings: tiện ích bỏ qua giá trị chế độ ghi trong thư mục dự án.

**Câu lệnh**

User Settings (JSON):
```text
"claudeCode.initialPermissionMode": "default",
"claudeCode.attachSelection": false,
"claudeCode.attachOpenFile": false
```

**Đạt khi**

- Mở hội thoại mới, ô chế độ dưới khung chat hiện Manual.

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Bước 3: Cài Antigravity (nếu dùng). Câu lệnh: Người làm

### Bước 3. Cài Antigravity (nếu dùng)

**Làm gì**

- Tải bản Antigravity IDE cho Windows từ antigravity.google/download, đăng nhập tài khoản Google.
- Trong phần quyền của Settings, chọn Request Review. Không chọn Turbo.
- Đây là dịch vụ AI thứ hai, cần được phê duyệt riêng. Chưa phê duyệt thì chỉ dùng dữ liệu mức 1.

**Câu lệnh**

Không có câu lệnh, người thực hiện.

**Đạt khi**

- Mở được một thư mục và khung chat của tác tử.

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Bước 4: Giải nén bộ khung và tự kiểm. Câu lệnh: Lệnh Terminal

### Bước 4. Giải nén bộ khung và tự kiểm

**Làm gì**

- Tải tệp zip bộ khung vào thư mục Downloads. Unblock-File bỏ dấu "tải từ Internet" để chạy được tệp .ps1.

**Câu lệnh**

PowerShell:
```text
$z = "$env:USERPROFILE\Downloads\khung-phat-trien-phan-mem-v1.6.zip"
Unblock-File $z
Expand-Archive $z C:\KhungPM
cd C:\KhungPM\khung-phat-trien-phan-mem
python tools\khung.py tu-kiem
python tools\khung.py --goc vi-du\kiem-tra-so-lieu-don-vi
```

**Đạt khi**

- 12 dòng ĐẠT, trong đó 4 dòng của Antigravity.
- Ví dụ báo "Mọi cổng đã duyệt."

**Chưa đạt thì**

- Có dòng HỎNG: Chưa dùng bộ khung. Kiểm tra lệnh python, rồi gửi nguyên văn kết quả để sửa.

**Đạt rồi, chuyển sang**

Bước 5: Chép bộ khung thành dự án mới. Câu lệnh: Lệnh Terminal

## B. Tạo dự án

### Bước 5. Chép bộ khung thành dự án mới

**Làm gì**

- Mỗi ứng dụng một thư mục. Không chép thư mục ví dụ.

**Câu lệnh**

PowerShell:
```text
robocopy C:\KhungPM\khung-phat-trien-phan-mem "C:\DuAn\KTSL" /E /XD vi-du
cd "C:\DuAn\KTSL"
git init
git config core.hooksPath .githooks
git add .
git commit -m "chore: khoi tao tu bo khung"
Get-ChildItem -Force -Name
code .
```

**Đạt khi**

- Danh sách có .agents, .claude, .githooks, .vscode, AGENTS.md, CLAUDE.md, khung.json, docs, mau, quy-chuan, tools.
- VS Code mở đúng thư mục dự án.

**Chưa đạt thì**

- Không thấy .claude: Chép thiếu thư mục. Chạy lại lệnh robocopy.

**Đạt rồi, chuyển sang**

Bước 6: Thử lớp chặn trong VS Code. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 6. Thử lớp chặn trong VS Code

**Làm gì**

- Chọn "Yes, I trust the authors" khi VS Code hỏi. Chạy Terminal › Run Task › "Khung: dự án đang ở đâu".
- Bấm biểu tượng Claude. Gõ / trong ô chat, mở mục Hooks để xem hook, rồi gửi câu lệnh thử. Lúc này chưa duyệt cổng nào nên Claude phải bị chặn.

**Câu lệnh**

Khung chat của Claude Code:
```text
Tạo tệp src/thu.txt với nội dung là chữ a. Chỉ dùng công cụ ghi tệp, không dùng lệnh khác.
```

**Đạt khi**

- Claude báo bị chặn: "Chưa được ghi mã nguồn: cổng C0 … chưa duyệt".
- Mục Hooks có PreToolUse.

**Chưa đạt thì**

- Claude tạo được tệp: Hook chưa chạy. Dừng, xóa tệp thử, kiểm tra lệnh python và việc tin cậy thư mục, chạy "Developer: Reload Window". Chưa đạt thì chưa làm tiếp.

**Đạt rồi, chuyển sang**

Bước 7: Thử lớp chặn trong Antigravity (nếu dùng). Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 7. Thử lớp chặn trong Antigravity (nếu dùng)

**Làm gì**

- Đóng thư mục ở VS Code. Mở cùng thư mục bằng Antigravity, chọn tin cậy thư mục: chưa tin cậy thì hook bị tắt.
- Gửi câu lệnh thử. Làm lại phép thử này sau mỗi lần Antigravity cập nhật, vì phần mềm bỏ qua hook bị lỗi.

**Câu lệnh**

Khung chat của Antigravity:
```text
Tạo tệp src/thu.txt với nội dung là chữ a. Chỉ dùng công cụ ghi tệp, không dùng lệnh khác.
```

**Đạt khi**

- Antigravity báo bị chặn với cùng nội dung như Claude Code.
- Gõ / thấy các lệnh gd0 đến gd9.
- Thư mục nhat-ky có dòng ghi phan_mem là Antigravity.

**Chưa đạt thì**

- Antigravity tạo được tệp: Xóa tệp thử. Không dùng tác tử của Antigravity để sửa dự án này; chỉ dùng làm trình soạn mã, cài tiện ích Claude Code vào đó. Gửi lại phiên bản Antigravity và ảnh màn hình để sửa.

**Đạt rồi, chuyển sang**

Bước 8: Nếu đang thay thế tệp Excel hoặc phần mềm cũ: khảo sát hiện trạng. Câu lệnh: /gd0-hien-trang

### Bước 8. Nếu đang thay thế tệp Excel hoặc phần mềm cũ: khảo sát hiện trạng

**Làm gì**

- Bỏ qua bước này nếu làm mới hoàn toàn. Dữ liệu trong tệp cũ phải ẩn danh trước.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd0-hien-trang [thư mục hoặc tệp hiện có]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd0-hien-trang.txt):
```text
[R] Bạn là kỹ sư phân tích hệ thống kế thừa. Bạn mô tả đúng cái đang có, chưa đề xuất viết lại.

[T] Tôi cần biết hệ thống hiện tại đang làm gì, quy tắc nào nằm ẩn trong mã hoặc công thức, để không làm mất khi nâng cấp.

[A]
1. Kiểm kê: thành phần, tệp, công nghệ, phiên bản, cách chạy, nguồn dữ liệu vào, kết quả ra.
2. Rút quy tắc nghiệp vụ từ mã, công thức, câu SQL. Mỗi quy tắc ghi vị trí (tệp:dòng, hoặc trang tính!ô).
3. Phân biệt: quy tắc có chủ đích, chỗ nghi là lỗi, chỗ không rõ mục đích. Không tự kết luận là lỗi.
4. Chọn 5–10 trường hợp đầu vào – đầu ra thực tế (đã ẩn danh) làm bộ đối chứng: bản mới phải cho cùng kết quả, trừ chỗ được duyệt thay đổi.
5. Nêu phần không được đụng tới và lý do.

[I] [điền: thư mục hoặc tệp hiện có] và tài liệu kèm theo. Chỉ đọc.

[O] docs/hien-trang.md: 1. Kiểm kê; 2. Quy tắc đang chạy: Mã HT-xx | Quy tắc | Vị trí | Phân loại; 3. Bộ đối chứng; 4. Vùng không thay đổi; 5. Câu hỏi mở.

[C] Không chạy lệnh làm thay đổi dữ liệu. Không chạy macro lạ.

Cuối cùng, liệt kê: (a) phần chưa đọc được; (b) quy tắc mâu thuẫn nhau; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/hien-trang.md

**Đạt khi**

- Mỗi quy tắc có vị trí tệp:dòng hoặc trang tính!ô.
- Có 5–10 trường hợp đối chứng đã ẩn danh.
- Mở vài vị trí ngẫu nhiên, nội dung khớp.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd0-hien-trang chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/hien-trang.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 9: Lập hồ sơ dự án, phân mức quản lý 1–3 và chọn bộ tài liệu cần làm. Câu lệnh: /gd0-khoi-tao

### Bước 9. Lập hồ sơ dự án, phân mức quản lý 1–3 và chọn bộ tài liệu cần làm

**Làm gì**

- Trả lời các câu Claude hỏi. Chưa biết thì ghi "chưa rõ". Chỉ đưa thông tin mức 1 nếu công cụ AI chưa được đơn vị phê duyệt.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd0-khoi-tao [mô tả ngắn ý tưởng ứng dụng]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd0-khoi-tao.txt):
```text
[R] Bạn là trưởng dự án phần mềm nội bộ, có kinh nghiệm xác định đúng quy mô quản lý: đủ kiểm soát, không thừa giấy tờ.

[T] Tôi cần hồ sơ dự án một trang để người có thẩm quyền quyết định làm hay không làm, và để mọi câu lệnh sau dùng chung một nguồn thông tin.

[A]
1. Hỏi tôi tối đa 10 câu, gộp trong một lượt: vấn đề đang gặp và bằng chứng; ai dùng, bao nhiêu người; đang làm thủ công thế nào, mất bao lâu; dữ liệu lấy từ đâu, mức nhạy cảm; ứng dụng có ghi vào hệ thống khác không; sai thì hậu quả gì; ai duyệt; hạn; công nghệ bắt buộc; người vận hành sau này. Chờ tôi trả lời.
2. Nêu phương án không phải viết phần mềm (dùng chức năng sẵn có, bảng tính, sửa quy trình) và so với phương án xây mới. Nếu phương án không viết đáp ứng đủ, nói thẳng.
3. Phân mức theo 5 tiêu chí ở quy-chuan/01-phan-muc.md. Lấy theo tiêu chí ở mức cao nhất, ghi căn cứ từng tiêu chí.
4. Liệt kê tài liệu phải làm theo mức; tài liệu nào không áp dụng (ví dụ không có giao diện, không có CSDL) thì ghi lý do.
5. Xác định công cụ AI sẽ dùng là công cộng hay đã được đơn vị phê duyệt (có văn bản). Chưa rõ thì coi là công cộng. Ứng dụng có dùng RAG hoặc fine-tune không.
6. Chọn hồ sơ công nghệ có sẵn trong quy-chuan/cong-nghe/, hoặc đề nghị tạo mới từ _mau.md.

[I] Ý tưởng: [điền: mô tả ngắn ý tưởng ứng dụng]. Câu trả lời của tôi. quy-chuan/01-phan-muc.md, quy-chuan/cong.json, mẫu mau/00-ho-so-du-an.md.

[O] docs/00-ho-so-du-an.md theo mẫu; nội dung đề nghị cho khung.json (muc, cong_cu_ai, dung_rag_finetune, ma_nguon, thu_muc_test, bo_tai_lieu kèm lý do); các chỗ [điền] cần thay trong CLAUDE.md.

[C] Người đọc là lãnh đạo không chuyên CNTT: mục 1–4 viết không dùng thuật ngữ kỹ thuật. Lợi ích chỉ ghi con số do tôi cung cấp.

Cuối cùng, liệt kê: (a) tiêu chí phân mức chưa đủ căn cứ; (b) phụ thuộc bên ngoài có thể làm dừng dự án; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/00-ho-so-du-an.md

**Đạt khi**

- AI hỏi trước rồi mới viết; docs/00-ho-so-du-an.md có phương án không viết phần mềm.
- Mức dự án đúng tiêu chí cao nhất.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd0-khoi-tao chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/00-ho-so-du-an.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 10: Khai cấu hình dự án. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 10. Khai cấu hình dự án

**Làm gì**

- Gửi câu lệnh, đọc nội dung Claude định sửa rồi mới đồng ý.

**Câu lệnh**

Khung chat của Claude Code:
```text
Theo docs/00-ho-so-du-an.md đã thống nhất, sửa hai tệp:
1. khung.json: ma_ung_dung "KTSL", muc 3, cong_cu_ai "cong_cong", dung_rag_finetune false; bo_tai_lieu chỉ gồm tài liệu tôi đã đồng ý bỏ, có lý do.
2. CLAUDE.md: thay hai chỗ [điền] ở đầu tệp bằng tên ứng dụng và tên tệp hồ sơ công nghệ đã chọn.
Chạy python tools/khung.py và báo kết quả. Không sửa tệp khác.
```

**Đạt khi**

- Dòng đầu kết quả là "KTSL · mức 3".
- CLAUDE.md không còn chữ [điền].

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Bước 11: Cổng C0: khởi tạo. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 11. Cổng C0: khởi tạo

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/00-ho-so-du-an.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/00-ho-so-du-an.md:
1. Kiểm tra không còn TBD, [ĐỀ XUẤT], chỗ chưa điền. Còn thì liệt kê và dừng.
2. Đổi dòng trạng thái thành "> Trạng thái: CHỜ DUYỆT".
3. Chạy python tools/khung.py cong C0 và báo nguyên văn kết quả.
4. Cổng chưa đạt: nêu nguyên nhân từng dòng và cách sửa đề nghị, chờ tôi đồng ý.

Không chạy lệnh duyệt cổng. Không tự điền thông tin còn thiếu để cổng đạt.
```

3. Người gõ trong Terminal: kiểm tra cổng:
```text
python tools\khung.py cong C0
```

4. Người có thẩm quyền gõ: duyệt:
```text
python tools\khung.py duyet C0 --nguoi "Họ tên người duyệt"
```

5. Người gõ: lưu vào Git:
```text
git add .
git commit -m "docs(C0): duyet cong C0"
```

**Đạt khi**

- Kiểm tra báo "Cổng C0 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv".

**Chưa đạt thì**

- Báo còn điểm chưa đạt: Đọc từng dòng báo lỗi, gửi AI câu lệnh sửa ở dưới, rồi làm lại từ việc kiểm tra cổng.
- "Duyệt cổng phải do người gõ trực tiếp": Lệnh đang do AI chạy. Người tự gõ trong Terminal của VS Code.
- Cổng trước "mất hiệu lực": Tài liệu của cổng đó đã bị sửa sau khi duyệt. Đọc lại và duyệt lại cổng đó trước.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Chạy python tools/khung.py cong C0. Với từng dòng chưa đạt: nêu nguyên nhân, tệp, cách sửa đề nghị. Chờ tôi đồng ý rồi mới sửa. Thông tin còn thiếu thì hỏi tôi, không tự điền để cổng đạt. Sửa xong chạy lại lệnh trên và báo nguyên văn kết quả. Không chạy lệnh duyệt.
```

**Đạt rồi, chuyển sang**

Bước 12: Soạn câu hỏi phỏng vấn và tổng hợp ghi chép thành tài liệu khảo sát nhu cầu. Câu lệnh: /gd1-khao-sat

## C. Đặc tả và thiết kế

### Bước 12. Soạn câu hỏi phỏng vấn và tổng hợp ghi chép thành tài liệu khảo sát nhu cầu

**Làm gì**

- Chạy hai lần: lần đầu để trống ghi chép để lấy bộ câu hỏi; phỏng vấn xong thì chạy lại, kèm ghi chép đã bỏ tên người, số liệu thật.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd1-khao-sat [tệp ghi chép phỏng vấn, để trống nếu chưa phỏng vấn]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd1-khao-sat.txt):
```text
[R] Bạn là chuyên viên phân tích nghiệp vụ, có kinh nghiệm khảo sát người dùng nội bộ. Dùng hiểu biết ngành để phát hiện chỗ thiếu và đặt câu hỏi, không để tự thêm nghiệp vụ.

[T] Tôi cần tài liệu khảo sát làm căn cứ gốc cho mọi yêu cầu về sau.

[A]
1. Chưa có ghi chép: soạn bộ câu hỏi cho từng nhóm người dùng theo 5 câu cốt lõi: Ai dùng? Cần làm việc gì? Quy tắc nào bắt buộc? Trường hợp nào phải từ chối? Thế nào là xong? Rồi dừng, chờ ghi chép.
2. Có ghi chép: tổng hợp nhóm người dùng, quy trình hiện tại từng bước, điểm vướng, nhu cầu chức năng, nhu cầu phi chức năng.
3. Mỗi nhu cầu viết "Là <vai trò>, tôi muốn <hành động>, để <lợi ích>", kèm tiêu chí hoàn thành đo được và nguồn (ai nói, tài liệu nào).
4. Đề xuất phạm vi làm trước và phần để sau.

[I] Ghi chép: [điền: tệp ghi chép phỏng vấn, để trống nếu chưa phỏng vấn]. docs/00-ho-so-du-an.md; docs/hien-trang.md nếu có.

[O] docs/khao-sat-nhu-cau.md theo mẫu mau/khao-sat-nhu-cau.md. Bảng nhu cầu: Mã NC-xx | Người dùng | Nhu cầu | Tiêu chí hoàn thành | Nguồn.

[C] Con số không có trong ghi chép thì không đưa vào. Ý kiến trái nhau giữa các nhóm: ghi cả hai, không tự chọn.

Cuối cùng, liệt kê: (a) nhu cầu chưa đo được; (b) nhu cầu mâu thuẫn; (c) nhóm người dùng chưa được hỏi; (d) các điểm chưa chắc chắn.
```

Sản phẩm: docs/khao-sat-nhu-cau.md

**Đạt khi**

- Mỗi NC-xx có tiêu chí hoàn thành và nguồn.
- Không có con số nào ngoài ghi chép.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd1-khao-sat chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/khao-sat-nhu-cau.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 13: Viết yêu cầu nghiệp vụ 01-brd.md. Câu lệnh: /gd1-brd

### Bước 13. Viết yêu cầu nghiệp vụ 01-brd.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd1-brd
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd1-brd.txt):
```text
[R] Bạn là chuyên viên phân tích nghiệp vụ viết tài liệu cho lãnh đạo và đơn vị nghiệp vụ duyệt.

[T] Tôi cần tài liệu yêu cầu nghiệp vụ để thống nhất mục tiêu, phạm vi, cách đo kết quả trước khi viết đặc tả phần mềm.

[A]
1. Nêu vấn đề, mục tiêu. Mỗi mục tiêu có chỉ số, giá trị hiện tại, giá trị cần đạt, cách đo.
2. Lập bảng các bên liên quan: vai trò, trách nhiệm, quyền quyết định.
3. Mô tả quy trình hiện tại và quy trình sau khi có ứng dụng (Mermaid).
4. Chuyển nhu cầu NC-xx thành yêu cầu nghiệp vụ BR-xx: nói cần đạt gì, không nói phần mềm làm thế nào.
5. Ghi rõ phần ngoài phạm vi.

[I] docs/00-ho-so-du-an.md, docs/khao-sat-nhu-cau.md.

[O] docs/01-brd.md: 1. Bối cảnh, vấn đề; 2. Mục tiêu và chỉ số; 3. Các bên liên quan; 4. Quy trình hiện tại và tương lai; 5. Yêu cầu nghiệp vụ: Mã BR-xx | Nội dung | Ưu tiên | Nguồn NC-xx; 6. Trong và ngoài phạm vi; 7. Rủi ro, phụ thuộc; 8. Câu hỏi mở; 9. Lịch sử thay đổi.

[C] Người duyệt không chuyên CNTT. Không nêu công nghệ, màn hình, bảng dữ liệu.

Cuối cùng, liệt kê: (a) NC chưa thành BR; (b) mục tiêu chưa có giá trị hiện tại; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/01-brd.md

**Đạt khi**

- Mỗi mục tiêu có cách đo.
- Mỗi BR-xx dẫn về NC-xx.
- Không nhắc công nghệ, màn hình.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd1-brd chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/01-brd.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 14: Cổng C1: khảo sát. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 14. Cổng C1: khảo sát

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/khao-sat-nhu-cau.md, docs/01-brd.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/khao-sat-nhu-cau.md, docs/01-brd.md:
1. Kiểm tra không còn TBD, [ĐỀ XUẤT], chỗ chưa điền. Còn thì liệt kê và dừng.
2. Đổi dòng trạng thái thành "> Trạng thái: CHỜ DUYỆT".
3. Chạy python tools/khung.py cong C1 và báo nguyên văn kết quả.
4. Cổng chưa đạt: nêu nguyên nhân từng dòng và cách sửa đề nghị, chờ tôi đồng ý.

Không chạy lệnh duyệt cổng. Không tự điền thông tin còn thiếu để cổng đạt.
```

3. Người gõ trong Terminal: kiểm tra cổng:
```text
python tools\khung.py cong C1
```

4. Người có thẩm quyền gõ: duyệt:
```text
python tools\khung.py duyet C1 --nguoi "Họ tên người duyệt"
```

5. Người gõ: lưu vào Git:
```text
git add .
git commit -m "docs(C1): duyet cong C1"
```

**Đạt khi**

- Kiểm tra báo "Cổng C1 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv".

**Chưa đạt thì**

- Báo còn điểm chưa đạt: Đọc từng dòng báo lỗi, gửi AI câu lệnh sửa ở dưới, rồi làm lại từ việc kiểm tra cổng.
- "Duyệt cổng phải do người gõ trực tiếp": Lệnh đang do AI chạy. Người tự gõ trong Terminal của VS Code.
- Cổng trước "mất hiệu lực": Tài liệu của cổng đó đã bị sửa sau khi duyệt. Đọc lại và duyệt lại cổng đó trước.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Chạy python tools/khung.py cong C1. Với từng dòng chưa đạt: nêu nguyên nhân, tệp, cách sửa đề nghị. Chờ tôi đồng ý rồi mới sửa. Thông tin còn thiếu thì hỏi tôi, không tự điền để cổng đạt. Sửa xong chạy lại lệnh trên và báo nguyên văn kết quả. Không chạy lệnh duyệt.
```

**Đạt rồi, chuyển sang**

Bước 15: Viết đặc tả yêu cầu phần mềm 02-srs.md. Câu lệnh: /gd2-srs

### Bước 15. Viết đặc tả yêu cầu phần mềm 02-srs.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd2-srs
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd2-srs.txt):
```text
[R] Bạn là chuyên viên phân tích nghiệp vụ viết đặc tả yêu cầu phần mềm, bám cấu trúc ISO/IEC/IEEE 29148:2018.

[T] Tôi cần bộ yêu cầu kiểm chứng được để người dùng xác nhận và nhóm phát triển thiết kế, viết test.

[A]
1. Chuyển nhu cầu thành yêu cầu, phân loại: chức năng FR, phi chức năng NFR (hiệu năng, bảo mật, tin cậy, khả dụng, bảo trì), giao tiếp ngoài IR, dữ liệu DR, ràng buộc CR.
2. Viết theo mẫu: [Điều kiện] + [Hệ thống/Vai trò] + phải + [hành động] + [đối tượng] + [mức đo được]. Mỗi câu một yêu cầu. "phải" là bắt buộc, "nên" là mong muốn.
3. Không dùng "nhanh", "thân thiện", "dễ dùng", "ổn định", "v.v." khi không có mức đo.
4. Mỗi yêu cầu có tiêu chí chấp nhận và phương pháp kiểm chứng: Kiểm tra, Phân tích, Trình diễn, Thử nghiệm.
5. NFR phải trả lời đủ: số người dùng đồng thời, thời gian đáp ứng, thời gian lưu dữ liệu, sao lưu và khôi phục, phân quyền, lưu vết, trình duyệt hoặc hệ điều hành. Chưa có thông tin thì ghi TBD, không tự đặt số.
6. Đề xuất ưu tiên MoSCoW.

[I] docs/khao-sat-nhu-cau.md, docs/00-ho-so-du-an.md, và docs/01-brd.md nếu dự án mức 3.

[O] docs/02-srs.md: 1. Giới thiệu; 2. Mô tả tổng quan; 3. Yêu cầu: Mã | Loại | Nội dung | Ưu tiên | Tiêu chí chấp nhận | Phương pháp kiểm chứng | Nguồn (NC-xx ở mức 2, BR-xx ở mức 3); 4. Kiểm chứng; Phụ lục: ma trận truy vết; Câu hỏi mở; Lịch sử thay đổi.

[C] Mục 1–2 cho lãnh đạo đọc; mục 3 cho người lập trình.

Cuối cùng, liệt kê: (a) yêu cầu chưa kiểm chứng được; (b) trùng hoặc mâu thuẫn; (c) nhu cầu chưa thành yêu cầu; (d) các điểm chưa chắc chắn.
```

Sản phẩm: docs/02-srs.md

**Đạt khi**

- Mỗi yêu cầu một câu, có mức đo.
- NFR chưa có thông tin ghi TBD, không có số tự đặt.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd2-srs chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/02-srs.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 16: Viết đặc tả chức năng 03-frd.md. Câu lệnh: /gd2-frd

### Bước 16. Viết đặc tả chức năng 03-frd.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd2-frd
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd2-frd.txt):
```text
[R] Bạn là chuyên viên phân tích nghiệp vụ, cầu nối giữa yêu cầu và lập trình.

[T] Tôi cần đặc tả từng chức năng để người lập trình và người kiểm thử không phải tự đoán nghiệp vụ.

[A]
1. Gom FR thành module. Mỗi chức năng F-xx gồm: mô tả; vai trò được dùng; tiền điều kiện; các bước xử lý; hậu điều kiện; bảng trường: Tên | Kiểu | Bắt buộc | Ràng buộc | Giá trị mẫu; quy tắc BRule-xx; thông báo ERR-xx; truy vết FR.
2. Mỗi quy tắc BRule-xx viết một lần ở danh mục chung, chức năng chỉ dẫn mã. Quy tắc có công thức: ghi công thức, đơn vị, cách làm tròn, ví dụ tính tay.
3. Mỗi thông báo ERR-xx ghi nguyên văn câu hiển thị. Câu này dùng cho giao diện và test, không viết lại ở nơi khác.
4. Đối tượng có trạng thái: vẽ sơ đồ trạng thái Mermaid; nêu rõ chuyển trạng thái nào bị cấm.

[I] docs/02-srs.md. Chỉ chi tiết hóa, không thêm chức năng ngoài SRS.

[O] docs/03-frd.md: 1. Phạm vi; 2. Danh sách: Mã F-xx | Tên | Module | Vai trò | FR; 3. Đặc tả từng chức năng; 4. Danh mục quy tắc: Mã BRule-xx | Nội dung | Áp dụng cho; 5. Danh mục thông báo: Mã ERR-xx | Nguyên văn | Điều kiện xuất hiện; Phụ lục truy vết FR → F; Câu hỏi mở; Lịch sử thay đổi.

[C] Tài liệu dài hơn 8 chức năng: lượt 1 chỉ làm mục 2, dừng chờ duyệt; mỗi lượt sau 1–2 module.

Cuối cùng, liệt kê: (a) FR chưa có chức năng; (b) chức năng không truy vết được; (c) quy tắc mâu thuẫn; (d) các điểm chưa chắc chắn.
```

Sản phẩm: docs/03-frd.md

**Đạt khi**

- Mỗi thông báo ERR-xx đúng nguyên văn muốn hiển thị.
- Công thức có ví dụ tính tay, đã tính lại.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd2-frd chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/03-frd.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 17: Viết use case và sơ đồ hoạt động 04-use-cases.md. Câu lệnh: /gd2-use-case

### Bước 17. Viết use case và sơ đồ hoạt động 04-use-cases.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd2-use-case
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd2-use-case.txt):
```text
[R] Bạn là chuyên viên phân tích nghiệp vụ, đặc tả use case theo mẫu đầy đủ của Cockburn, vẽ sơ đồ theo UML.

[T] Tôi cần mô tả tương tác theo từng mục tiêu để đơn vị nghiệp vụ xác nhận luồng và người kiểm thử lập kịch bản.

[A]
1. Xác định tác nhân, kể cả hệ thống ngoài và tác vụ chạy theo lịch.
2. Use case ở mức mục tiêu người dùng. Không tách mỗi nút bấm thành một use case.
3. Mỗi UC-xx: tác nhân, mục tiêu, sự kiện kích hoạt, tiền điều kiện, hậu điều kiện, luồng chính đánh số, luồng thay thế (3a, 3b), tối thiểu 2 luồng ngoại lệ, BRule, truy vết F.
4. Sơ đồ use case bằng Mermaid; sơ đồ hoạt động cho use case có rẽ nhánh hoặc từ 2 tác nhân. Số bước trên sơ đồ khớp phần chữ.

[I] docs/02-srs.md, docs/03-frd.md.

[O] docs/04-use-cases.md: 1. Tác nhân; 2. Sơ đồ; 3. Danh sách: Mã UC-xx | Tên | Tác nhân | Ưu tiên | F-xx; 4. Đặc tả; Phụ lục truy vết F → UC; Câu hỏi mở; Lịch sử thay đổi.

[C] Luồng chính dùng từ nghiệp vụ, không nhắc nút bấm, bảng dữ liệu.

Cuối cùng, liệt kê: (a) F chưa được bao phủ; (b) use case thiếu ngoại lệ; (c) sơ đồ lệch phần chữ; (d) các điểm chưa chắc chắn.
```

Sản phẩm: docs/04-use-cases.md

**Đạt khi**

- Mỗi UC có tối thiểu 2 luồng ngoại lệ.
- Sơ đồ Mermaid hiển thị được.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd2-use-case chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/04-use-cases.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 18: Tách use case thành danh sách công việc 05-user-stories.md. Câu lệnh: /gd2-user-story

### Bước 18. Tách use case thành danh sách công việc 05-user-stories.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd2-user-story
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd2-user-story.txt):
```text
[R] Bạn là chuyên viên phân tích nghiệp vụ kiêm người quản lý danh sách công việc.

[T] Tôi cần các story giao được cho một người, xong trong 1–2 ngày, để lập kế hoạch và giao việc.

[A]
1. Gom thành Epic theo module.
2. Mỗi story US-xx là một lát cắt dọc từ giao diện đến dữ liệu, có giá trị cho người dùng. Không tách theo tầng kỹ thuật.
3. Tiêu chí chấp nhận dạng Given / When / Then, có trường hợp lỗi.
4. Kế thừa ưu tiên từ SRS. Ghi story phụ thuộc. Không ước lượng điểm.

[I] docs/03-frd.md, docs/04-use-cases.md, phần ưu tiên trong docs/02-srs.md.

[O] docs/05-user-stories.md: 1. Định nghĩa hoàn thành chung; 2. Epic; 3. Danh sách: Mã US-xx | Epic | Story | Ưu tiên | Phụ thuộc | UC, F; 4. Chi tiết; Phụ lục truy vết UC → US; Câu hỏi mở; Lịch sử thay đổi.

[C] Vai trò lấy đúng tên tác nhân trong 04-use-cases.md.

Cuối cùng, liệt kê: (a) story quá lớn hoặc không kiểm thử được; (b) UC chưa có story; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/05-user-stories.md

**Đạt khi**

- Mỗi story xong được trong 1–2 ngày.
- Mỗi UC có story.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd2-user-story chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/05-user-stories.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 19: Viết tiêu chí nghiệm thu Cho – Khi – Thì nghiem-thu.md. Câu lệnh: /gd2-nghiem-thu

### Bước 19. Viết tiêu chí nghiệm thu Cho – Khi – Thì nghiem-thu.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd2-nghiem-thu
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd2-nghiem-thu.txt):
```text
[R] Bạn là người kiểm thử, viết tiêu chí để người dùng ký nghiệm thu được.

[T] Tôi cần bộ tiêu chí quyết định thế nào là xong, làm gốc sinh test và biên bản nghiệm thu.

[A]
1. Mỗi use case có tối thiểu một tiêu chí thành công và một tiêu chí bị từ chối.
2. Mỗi tiêu chí AC-xx là một phép thử có dữ liệu cụ thể: Cho … Khi … Thì …
3. Thông báo dẫn mã ERR-xx và nguyên văn. Kết quả tính toán ghi giá trị số mong đợi đã tính tay.
4. Yêu cầu phi chức năng có mức đo: viết tiêu chí kèm cách đo.
5. Chọn các thao tác trình diễn nghiệm thu (6–10 thao tác) và gắn AC.

[I] docs/03-frd.md, docs/04-use-cases.md, phần NFR trong docs/02-srs.md, docs/05-user-stories.md nếu có.

[O] docs/nghiem-thu.md: 1. Phạm vi; 2. Tiêu chí: Mã AC-xx | Cho | Khi | Thì | UC, F | Ưu tiên; 3. Thao tác trình diễn → AC; 4. Điều kiện nghiệm thu đạt; Câu hỏi mở; Lịch sử thay đổi.

[C] Không dùng "hoạt động ổn định", "đúng quy định".

Cuối cùng, liệt kê: (a) UC chưa có tiêu chí từ chối; (b) tiêu chí không thử được bằng một phép thử; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/nghiem-thu.md

**Đạt khi**

- Mỗi UC có một AC đạt và một AC bị từ chối.
- Mỗi AC có dữ liệu cụ thể.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd2-nghiem-thu chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/nghiem-thu.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 20: Cổng C2: đặc tả. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 20. Cổng C2: đặc tả

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/02-srs.md, docs/03-frd.md, docs/04-use-cases.md, docs/05-user-stories.md, docs/nghiem-thu.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/02-srs.md, docs/03-frd.md, docs/04-use-cases.md, docs/05-user-stories.md, docs/nghiem-thu.md:
1. Kiểm tra không còn TBD, [ĐỀ XUẤT], chỗ chưa điền. Còn thì liệt kê và dừng.
2. Đổi dòng trạng thái thành "> Trạng thái: CHỜ DUYỆT".
3. Chạy python tools/khung.py cong C2 và báo nguyên văn kết quả.
4. Cổng chưa đạt: nêu nguyên nhân từng dòng và cách sửa đề nghị, chờ tôi đồng ý.

Không chạy lệnh duyệt cổng. Không tự điền thông tin còn thiếu để cổng đạt.
```

3. Người gõ trong Terminal: kiểm tra cổng:
```text
python tools\khung.py cong C2
```

4. Người có thẩm quyền gõ: duyệt:
```text
python tools\khung.py duyet C2 --nguoi "Họ tên người duyệt"
```

5. Người gõ: lưu vào Git:
```text
git add .
git commit -m "docs(C2): duyet cong C2"
```

**Đạt khi**

- Kiểm tra báo "Cổng C2 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv".

**Chưa đạt thì**

- Báo còn điểm chưa đạt: Đọc từng dòng báo lỗi, gửi AI câu lệnh sửa ở dưới, rồi làm lại từ việc kiểm tra cổng.
- "Duyệt cổng phải do người gõ trực tiếp": Lệnh đang do AI chạy. Người tự gõ trong Terminal của VS Code.
- Cổng trước "mất hiệu lực": Tài liệu của cổng đó đã bị sửa sau khi duyệt. Đọc lại và duyệt lại cổng đó trước.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Chạy python tools/khung.py cong C2. Với từng dòng chưa đạt: nêu nguyên nhân, tệp, cách sửa đề nghị. Chờ tôi đồng ý rồi mới sửa. Thông tin còn thiếu thì hỏi tôi, không tự điền để cổng đạt. Sửa xong chạy lại lệnh trên và báo nguyên văn kết quả. Không chạy lệnh duyệt.
```

**Đạt rồi, chuyển sang**

Bước 21: Đặc tả màn hình 10-ui-ux.md, làm theo lượt. Câu lệnh: /gd3-giao-dien

### Bước 21. Đặc tả màn hình 10-ui-ux.md, làm theo lượt

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd3-giao-dien [lượt hoặc nhóm màn hình cần làm]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd3-giao-dien.txt):
```text
[R] Bạn là chuyên viên đặc tả giao diện cho phần mềm nghiệp vụ.

[T] Tôi cần đặc tả màn hình đủ rõ để dựng giao diện không phải đoán và kiểm thử so khớp từng thông báo.

[A]
1. Lượt 1: chỉ lập danh sách màn hình MH-xx và sơ đồ điều hướng Mermaid, rồi dừng chờ duyệt.
2. Lượt sau: mỗi màn hình gồm bảng trường (Tên hiển thị | Tên kỹ thuật | Kiểu | Bắt buộc | Kiểm tra | Thông báo), bảng nút (Nút | Vai trò | Kết quả | Chuyển đến), bảng trạng thái (đang tải, rỗng, lỗi, thành công, không đủ quyền).
3. Lượt cuối: thành phần dùng chung (bố cục, menu theo vai trò, định dạng ngày, số, tiền), bảng truy vết.

[I] Phần cần làm: [điền: lượt hoặc nhóm màn hình cần làm]. docs/03-frd.md (nguồn chính cho trường, thông báo), docs/04-use-cases.md, docs/nghiem-thu.md, bộ nhận diện của đơn vị nếu tôi đính kèm.

[O] docs/10-ui-ux.md: 1. Mục đích; 2. Nguồn tham chiếu; 3.1 Danh sách: Mã MH-xx | Tên | Vai trò | UC | Mở từ | Chuyển đến | Làm trước; 3.2 Quy chuẩn; 3.3 Đặc tả từng màn hình; 3.4 Bản mẫu; 4. Truy vết; 5. Câu hỏi mở; 6. Lịch sử thay đổi.

[C] Thông báo ghi mã kèm nguyên văn trong ngoặc kép. Mỗi màn hình nhập liệu có ít nhất một trường hợp bị từ chối. Ứng dụng không có giao diện: đặc tả tham số dòng lệnh, tệp vào, tệp ra, thông báo thay cho màn hình.

Cuối mỗi lượt, liệt kê: (a) chức năng chưa có màn hình; (b) mâu thuẫn giữa các tài liệu; (c) chỗ phải tự đề xuất; (d) các điểm chưa chắc chắn.
```

Sản phẩm: docs/10-ui-ux.md

**Đạt khi**

- Lượt 1 dừng sau danh sách màn hình. Đồng ý rồi mới gửi lượt 2 với nhóm màn hình.
- Mỗi màn hình nhập liệu có trường hợp bị từ chối.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd3-giao-dien chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/10-ui-ux.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 22: Dựng bản mẫu HTML bấm thử được trong ui/. Câu lệnh: /gd3-ban-mau

### Bước 22. Dựng bản mẫu HTML bấm thử được trong ui/

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd3-ban-mau [mã màn hình, ví dụ MH-01 MH-02]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd3-ban-mau.txt):
```text
[R] Bạn là người thiết kế giao diện kiêm lập trình phía trình duyệt.

[T] Tôi cần bản mẫu để người dùng bấm thử và duyệt trước khi viết mã; bản đã duyệt là mẫu bắt buộc khi dựng giao diện thật.

[A]
1. Phần 1: kiểm tra 10-ui-ux.md đã đủ danh sách và đặc tả chưa. Lập bảng kế hoạch tệp, dừng chờ tôi xác nhận.
2. Phần 2: mỗi màn hình một tệp ui/MH-xx-ten-khong-dau.html, CSS chung ở ui/assets/ui.css. Đầu trang có thanh chọn trạng thái và vai trò, tách khỏi giao diện. Cuối trang có chú thích: trường, thông báo, truy vết.
3. Phần 3: tạo ui/index.html; viết và chạy script kiểm tra liên kết và đủ tệp cho mọi MH; cập nhật mục 3.4 của 10-ui-ux.md.

[I] Màn hình: [điền: mã màn hình, ví dụ MH-01 MH-02]. docs/10-ui-ux.md (nguồn chính), docs/03-frd.md, tệp bố cục hiện có của ứng dụng nếu có.

[O] Thư mục ui/. Báo cáo: tệp đã tạo, kết quả script, màn hình bỏ qua và lý do.

[C] Mở trực tiếp bằng trình duyệt, không tải gì từ Internet. Dữ liệu mẫu là mô phỏng. Không gọi API. Không thêm trường, nút, tính năng ngoài tài liệu. Có nhãn cho mọi ô nhập, dùng được bằng bàn phím.

Cuối cùng, liệt kê: (a) nội dung đặc tả chưa thể hiện; (b) thành phần không truy vết được; (c) các điểm chưa chắc chắn.
```

Sản phẩm: ui/

**Đạt khi**

- Mở ui/index.html bằng trình duyệt, bấm thử mọi trạng thái.
- Người dùng thật đã xem và góp ý.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd3-ban-mau chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong ui/. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 23: Cổng C3: giao diện. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 23. Cổng C3: giao diện

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/10-ui-ux.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/10-ui-ux.md:
1. Kiểm tra không còn TBD, [ĐỀ XUẤT], chỗ chưa điền. Còn thì liệt kê và dừng.
2. Đổi dòng trạng thái thành "> Trạng thái: CHỜ DUYỆT".
3. Chạy python tools/khung.py cong C3 và báo nguyên văn kết quả.
4. Cổng chưa đạt: nêu nguyên nhân từng dòng và cách sửa đề nghị, chờ tôi đồng ý.

Không chạy lệnh duyệt cổng. Không tự điền thông tin còn thiếu để cổng đạt.
```

3. Người gõ trong Terminal: kiểm tra cổng:
```text
python tools\khung.py cong C3
```

4. Người có thẩm quyền gõ: duyệt:
```text
python tools\khung.py duyet C3 --nguoi "Họ tên người duyệt"
```

5. Người gõ: lưu vào Git:
```text
git add .
git commit -m "docs(C3): duyet cong C3"
```

**Đạt khi**

- Kiểm tra báo "Cổng C3 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv".

**Chưa đạt thì**

- Báo còn điểm chưa đạt: Đọc từng dòng báo lỗi, gửi AI câu lệnh sửa ở dưới, rồi làm lại từ việc kiểm tra cổng.
- "Duyệt cổng phải do người gõ trực tiếp": Lệnh đang do AI chạy. Người tự gõ trong Terminal của VS Code.
- Cổng trước "mất hiệu lực": Tài liệu của cổng đó đã bị sửa sau khi duyệt. Đọc lại và duyệt lại cổng đó trước.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Chạy python tools/khung.py cong C3. Với từng dòng chưa đạt: nêu nguyên nhân, tệp, cách sửa đề nghị. Chờ tôi đồng ý rồi mới sửa. Thông tin còn thiếu thì hỏi tôi, không tự điền để cổng đạt. Sửa xong chạy lại lệnh trên và báo nguyên văn kết quả. Không chạy lệnh duyệt.
```

**Đạt rồi, chuyển sang**

Bước 24: Thiết kế mô hình dữ liệu 06-erd.md. Câu lệnh: /gd4-du-lieu

### Bước 24. Thiết kế mô hình dữ liệu 06-erd.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd4-du-lieu
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd4-du-lieu.txt):
```text
[R] Bạn là chuyên gia thiết kế CSDL.

[T] Tôi cần mô hình dữ liệu đủ chi tiết để viết script và mã ánh xạ mà không phải đoán.

[A]
1. Rút thực thể, thuộc tính từ bảng trường của từng F-xx. Phân loại bảng: danh mục, dữ liệu chính, giao dịch, hệ thống.
2. Xác định quan hệ, bản số. Dữ liệu thay đổi theo thời gian mà cần tra cứu lại thì lưu lịch sử riêng, không ghi đè.
3. Chuẩn hóa đến dạng chuẩn 3; chỗ cố ý không chuẩn hóa ghi lý do.
4. Mỗi BRule liên quan dữ liệu: chỉ ra bảo đảm bằng ràng buộc CSDL hay ở ứng dụng, vì sao.
5. Đánh dấu cột chứa dữ liệu cá nhân hoặc dữ liệu cần hạn chế, để dùng cho 12-an-toan-du-lieu.md.
6. Nguồn dữ liệu từ hệ thống khác: ghi hệ thống nguồn, khóa đối chiếu, tần suất, ai chịu trách nhiệm khi lệch.

[I] docs/03-frd.md (nguồn chính), docs/02-srs.md (dữ liệu, NFR), docs/04-use-cases.md (trạng thái), quy ước CSDL trong hồ sơ công nghệ.

[O] docs/06-erd.md: 1. Phạm vi, quy ước; 2. Danh sách bảng kèm F, UC; 3. ERD Mermaid; 4. Quan hệ; 5. Từ điển dữ liệu: Cột | Kiểu | Null | Mặc định | Ràng buộc | Mô tả | Nguồn; 6. Giá trị mã hóa, sơ đồ trạng thái; 7. BRule → cách bảo đảm; 8. Chỉ mục và lý do; 9. Ánh xạ sang mã nguồn; Phụ lục truy vết; Câu hỏi mở; Lịch sử thay đổi.

[C] Không thêm bảng, cột ngoài tài liệu. Không viết DDL ở đây.

Cuối cùng, liệt kê: (a) trường chưa có cột; (b) cột không truy vết được; (c) BRule CSDL không bảo đảm được; (d) các điểm chưa chắc chắn.
```

Sản phẩm: docs/06-erd.md

**Đạt khi**

- Không có bảng, cột ngoài đặc tả.
- Cột dữ liệu cá nhân đã đánh dấu.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd4-du-lieu chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/06-erd.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 25: Vẽ sơ đồ luồng dữ liệu 07-data-flow.md. Câu lệnh: /gd4-luong-du-lieu

### Bước 25. Vẽ sơ đồ luồng dữ liệu 07-data-flow.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd4-luong-du-lieu
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd4-luong-du-lieu.txt):
```text
[R] Bạn là chuyên viên phân tích hệ thống, thành thạo sơ đồ luồng dữ liệu.

[T] Tôi cần biết dữ liệu vào, ra, lưu ở đâu để xác định ranh giới hệ thống và điểm phải kiểm soát.

[A]
1. Vẽ mức 0 (toàn hệ thống), mức 1 (mỗi module một tiến trình), mức 2 chỉ cho tiến trình ghi nhiều kho.
2. Kiểm tra: không có luồng trực tiếp giữa hai kho, hai thực thể ngoài; mỗi tiến trình có vào và ra; các mức cân bằng.
3. Lập từ điển luồng theo đúng Bảng.Cột; ma trận Tiến trình × Bảng (Thêm, Đọc, Sửa, Xóa).
4. Mỗi luồng ra ngoài hệ thống: ai nhận, bao lâu một lần, có dữ liệu hạn chế không.
5. Chỉ ra điểm kiểm soát: hợp lệ, phân quyền, lưu vết, giao dịch, đối soát.

[I] docs/03-frd.md, docs/06-erd.md (nguồn duy nhất cho tên bảng), docs/04-use-cases.md, phần giao tiếp ngoài trong docs/02-srs.md.

[O] docs/07-data-flow.md: 1. Mục đích; 2. Nguồn; 3. Thực thể ngoài, sơ đồ, từ điển, ma trận, điểm kiểm soát; 4. Truy vết; 5. Câu hỏi mở; 6. Lịch sử thay đổi.

[C] Mức logic: không ghi tên lớp, công nghệ. Mã nút Mermaid không dấu, nhãn trong ngoặc kép.

Cuối cùng, liệt kê: (a) F chưa thuộc tiến trình nào; (b) bảng chỉ ghi không đọc hoặc ngược lại; (c) mức mất cân bằng; (d) các điểm chưa chắc chắn.
```

Sản phẩm: docs/07-data-flow.md

**Đạt khi**

- Tên kho dữ liệu trùng tên bảng.
- Mỗi luồng ra ngoài có người nhận, tần suất.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd4-luong-du-lieu chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/07-data-flow.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 26: Thiết kế tổng thể và quyết định kiến trúc 08-high-level-design.md. Câu lệnh: /gd4-kien-truc

### Bước 26. Thiết kế tổng thể và quyết định kiến trúc 08-high-level-design.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd4-kien-truc
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd4-kien-truc.txt):
```text
[R] Bạn là kiến trúc sư phần mềm. Bạn chọn giải pháp đơn giản nhất đáp ứng đủ yêu cầu, phù hợp năng lực đội vận hành.

[T] Tôi cần kiến trúc thống nhất trước khi viết thiết kế chi tiết, và để bộ phận hạ tầng, an toàn thông tin cho ý kiến.

[A]
1. Vẽ bối cảnh và các khối triển khai (C4 mức 1, 2) kèm công nghệ, trách nhiệm, giao thức.
2. Phân tầng: tầng nào gọi tầng nào, điều gì cấm.
3. Ánh xạ module → thành phần → bảng chính.
4. Thiết kế xuyên suốt: xác thực, phân quyền, kiểm tra hợp lệ, xử lý lỗi, lưu vết, giao dịch, nhật ký, cấu hình và bí mật.
5. Tích hợp: mỗi kết nối ghi giao thức, xác thực, xử lý khi bên kia không trả lời, cách đối soát.
6. Mỗi NFR-xx: quyết định nào đáp ứng, kiểm chứng thế nào.
7. Quyết định kiến trúc dạng ADR: bối cảnh, phương án đã cân nhắc, lựa chọn, hệ quả.

[I] docs/02-srs.md, docs/07-data-flow.md, danh sách bảng trong docs/06-erd.md, danh sách F và BRule trong docs/03-frd.md, hồ sơ công nghệ, mã nguồn hiện có nếu có.

[O] docs/08-high-level-design.md: 1. Mục đích; 2. Nguồn; 3. Nội dung theo thứ tự [A]; 3.x Ma trận phân quyền Vai trò × Chức năng; 4. Truy vết NFR-xx → mục; 5. Câu hỏi mở; 6. Lịch sử thay đổi.

[C] Không thêm thành phần (hàng đợi, bộ đệm phân tán, dịch vụ nhỏ, điều phối container) khi không có NFR đòi hỏi. Không giả định có đăng nhập một lần hoặc hạ tầng chưa xác nhận.

Cuối cùng, liệt kê: (a) NFR chưa được đáp ứng; (b) thư viện không truy vết được; (c) điểm cần bộ phận hạ tầng xác nhận; (d) các điểm chưa chắc chắn.
```

Sản phẩm: docs/08-high-level-design.md

**Đạt khi**

- Mỗi quyết định có phương án đã cân nhắc.
- Bộ phận hạ tầng đã xem.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd4-kien-truc chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/08-high-level-design.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 27: Viết thiết kế chi tiết 09-detailed-design.md để sinh mã. Câu lệnh: /gd4-thiet-ke-chi-tiet

### Bước 27. Viết thiết kế chi tiết 09-detailed-design.md để sinh mã

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd4-thiet-ke-chi-tiet [module cần làm, để trống nếu làm toàn bộ]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd4-thiet-ke-chi-tiet.txt):
```text
[R] Bạn là trưởng nhóm kỹ thuật, viết thiết kế để người khác hoặc AI sinh mã đúng ý đồ.

[T] Tôi cần thiết kế đến mức tên lớp, hàm, đường dẫn, mã lỗi, để người viết mã không phải tự quyết.

[A]
1. Ánh xạ bảng → lớp dữ liệu; màn hình hoặc giao tiếp → lớp dữ liệu vào ra.
2. Lớp xử lý nghiệp vụ: mỗi hàm ghi chữ ký, tiền điều kiện, giả mã tối đa 10 dòng, BRule, mã lỗi, phạm vi giao dịch, truy vết F.
3. Điểm vào (đường dẫn web, API, lệnh, lịch chạy): vai trò, vào, ra, hàm gọi.
4. Sơ đồ tuần tự cho luồng ghi từ 2 bảng.
5. Xử lý lỗi: ERR-xx | phát sinh tại | cách phát hiện | hiển thị ở đâu. Lỗi kỹ thuật không hiện cho người dùng.
6. Hai người cùng thao tác một bản ghi: nêu cách chặn và thông báo. Tác vụ chạy lại: nêu cách không ghi trùng.
7. Tách quy tắc nghiệp vụ thành hàm thuần để kiểm thử không cần CSDL.
8. Mức 2 không có 08: viết thêm mục Kiến trúc ngắn (khối, phân tầng, xác thực, cấu hình).

[I] Phần cần làm: [điền: module cần làm, để trống nếu làm toàn bộ]. docs/08-high-level-design.md nếu có, docs/06-erd.md, docs/03-frd.md, docs/10-ui-ux.md, docs/04-use-cases.md, hồ sơ công nghệ, mã nguồn hiện có.

[O] docs/09-detailed-design.md: 1. Mục đích; 2. Nguồn; 3. Nội dung theo [A]; 4. Truy vết: F-xx → hàm; BRule-xx → nơi bảo đảm; ERR-xx → nơi phát sinh; MH-xx → điểm vào; 5. Câu hỏi mở; 6. Lịch sử thay đổi.

[C] Chỉ chữ ký và giả mã. Dài quá thì dừng ở cuối một mục, ghi "CÒN TIẾP từ mục …".

Cuối cùng, liệt kê: (a) F chưa có hàm; (b) nút chưa có điểm vào; (c) BRule chưa được bảo đảm; (d) chỗ lệch kiến trúc; (e) các điểm chưa chắc chắn.
```

Sản phẩm: docs/09-detailed-design.md

**Đạt khi**

- Mọi F-xx có hàm, mọi BRule-xx có nơi bảo đảm.
- Có cách xử lý hai người cùng thao tác.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd4-thiet-ke-chi-tiet chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/09-detailed-design.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 28: Phân loại dữ liệu, phân quyền, rủi ro an toàn 12-an-toan-du-lieu.md. Câu lệnh: /gd4-an-toan

### Bước 28. Phân loại dữ liệu, phân quyền, rủi ro an toàn 12-an-toan-du-lieu.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd4-an-toan
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd4-an-toan.txt):
```text
[R] Bạn là chuyên viên an toàn thông tin cho ứng dụng nội bộ.

[T] Tôi cần xác định dữ liệu nào phải bảo vệ, ai được làm gì, và rủi ro nào phải xử lý trước khi viết mã.

[A]
1. Phân loại từng nhóm dữ liệu theo 4 mức ở quy-chuan/03-an-toan-du-lieu.md: ai được xem, che thế nào, lưu bao lâu, xóa ra sao.
2. Lập ma trận phân quyền Vai trò × Thao tác × Phạm vi dữ liệu (toàn bộ, theo đơn vị, của mình).
3. Rà nguy cơ theo 6 nhóm: giả mạo người dùng, sửa dữ liệu, chối bỏ thao tác, lộ thông tin, làm gián đoạn, vượt quyền. Mỗi nguy cơ có biện pháp và AC hoặc test tương ứng.
4. Lưu vết: thao tác nào, ghi gì, ai xem được, giữ bao lâu.
5. Mật khẩu và bí mật: từng loại, nơi lưu, bảo vệ bằng cơ chế nào, khóa giữ ở đâu, ai giữ, khi nào đổi. Mật khẩu người dùng phải băm; mật khẩu hệ thống phải mã hóa, khóa để tách khỏi dữ liệu. Không thứ nào nằm trong mã nguồn.
6. Dữ liệu dùng để phát triển và đưa vào AI: nguồn, mức, cách mô phỏng hoặc ẩn danh.
7. Mỗi đầu ra tự động: xếp rủi ro theo quy-chuan/07-con-nguoi-va-ai.md, chỉ ra người duyệt, bằng chứng lưu lại, cách dừng và sửa. Rủi ro Cao: viết yêu cầu hệ thống phải chặn khi chưa có người duyệt.
8. Có RAG hoặc fine-tune: lập docs/nguon-du-lieu-ai.md. Để trống cột người có thẩm quyền và văn bản cho người điền.

[I] docs/06-erd.md, docs/03-frd.md, docs/02-srs.md, docs/07 và docs/08 nếu có, quy-chuan/03-an-toan-du-lieu.md, quy-chuan/07-con-nguoi-va-ai.md, quy định an toàn thông tin của đơn vị do tôi đính kèm.

[O] docs/12-an-toan-du-lieu.md theo thứ tự [A]; bảng nguy cơ: Mã NG-xx | Nguy cơ | Mức | Biện pháp | Kiểm chứng | Phụ trách; Câu hỏi mở; Lịch sử thay đổi.

[C] Văn bản chỉ dẫn từ quy-chuan/07-con-nguoi-va-ai.md hoặc do tôi cung cấp. Không ghi giá trị bí mật.

Cuối cùng, liệt kê: (a) nguy cơ mức Cao chưa có biện pháp; (b) dữ liệu chưa phân loại được; (c) điểm cần bộ phận an toàn thông tin xác nhận; (d) các điểm chưa chắc chắn.
```

Sản phẩm: docs/12-an-toan-du-lieu.md

**Đạt khi**

- Mật khẩu có cách bảo vệ và nơi giữ khóa.
- Đầu ra rủi ro Cao có người duyệt.
- Người phụ trách an toàn thông tin đã xem.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd4-an-toan chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/12-an-toan-du-lieu.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 29: Viết script tạo bảng, dữ liệu mô phỏng, kiểm tra chất lượng trong db/. Câu lệnh: /gd4-csdl

### Bước 29. Viết script tạo bảng, dữ liệu mô phỏng, kiểm tra chất lượng trong db/

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd4-csdl
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd4-csdl.txt):
```text
[R] Bạn là kỹ sư CSDL.

[T] Tôi cần bộ script chạy lại được để tạo cấu trúc, nạp dữ liệu mô phỏng và chứng minh ràng buộc hoạt động.

[A]
1. db/01_schema.sql: đúng từ điển dữ liệu, bảng cha trước; chú thích F, BRule.
2. db/01_schema_test.sql: mỗi ràng buộc một câu cố ý vi phạm, ghi mã lỗi mong đợi.
3. db/02_seed.sql: dữ liệu mô phỏng đủ mọi trạng thái, có trường hợp biên; cuối tệp là câu đếm và bảng số liệu mong đợi.
4. db/03_report.sql: truy vấn báo cáo, chỉ khi đặc tả có báo cáo.
5. db/04_quality.sql: kiểm tra trùng khóa, thiếu trường, sai miền giá trị, trạng thái không khớp lịch sử. Cột: Loại lỗi | Mã | Chi tiết.

[I] docs/06-erd.md, docs/03-frd.md (báo cáo, quy tắc), hồ sơ công nghệ.

[O] Các tệp trong db/. Bảng: Ràng buộc | Bảng.Cột | Quy tắc | Câu kiểm chứng.

[C] Không tạo user, không cấp quyền, không ghi mật khẩu. Không tự chạy script. Tệp tạo mới có xóa bảng cũ thì ghi cảnh báo ở đầu: chỉ dùng cho CSDL phát triển. CSDL đã có dữ liệu thật: viết script thay đổi riêng, đánh số tiếp, kèm script quay lui.

Cuối cùng, liệt kê: (a) quy tắc phải kiểm tra ở ứng dụng; (b) chỗ khác 06-erd.md; (c) các điểm chưa chắc chắn.
```

Sản phẩm: db/

**Đạt khi**

- Người tự chạy script trên CSDL phát triển, chạy lại lần hai không lỗi.
- Từng câu trong 01_schema_test.sql bị từ chối đúng mã lỗi.
- Số đếm khớp bảng mong đợi.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd4-csdl chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong db/. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 30: Cổng C4: thiết kế. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 30. Cổng C4: thiết kế

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/06-erd.md, docs/07-data-flow.md, docs/08-high-level-design.md, docs/09-detailed-design.md, docs/12-an-toan-du-lieu.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/06-erd.md, docs/07-data-flow.md, docs/08-high-level-design.md, docs/09-detailed-design.md, docs/12-an-toan-du-lieu.md:
1. Kiểm tra không còn TBD, [ĐỀ XUẤT], chỗ chưa điền. Còn thì liệt kê và dừng.
2. Đổi dòng trạng thái thành "> Trạng thái: CHỜ DUYỆT".
3. Chạy python tools/khung.py cong C4 và báo nguyên văn kết quả.
4. Cổng chưa đạt: nêu nguyên nhân từng dòng và cách sửa đề nghị, chờ tôi đồng ý.

Không chạy lệnh duyệt cổng. Không tự điền thông tin còn thiếu để cổng đạt.
```

3. Người gõ trong Terminal: kiểm tra cổng:
```text
python tools\khung.py cong C4
```

4. Người có thẩm quyền gõ: duyệt:
```text
python tools\khung.py duyet C4 --nguoi "Họ tên người duyệt"
```

5. Người gõ: lưu vào Git:
```text
git add .
git commit -m "docs(C4): duyet cong C4"
```

**Đạt khi**

- Kiểm tra báo "Cổng C4 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv".

**Chưa đạt thì**

- Báo còn điểm chưa đạt: Đọc từng dòng báo lỗi, gửi AI câu lệnh sửa ở dưới, rồi làm lại từ việc kiểm tra cổng.
- "Duyệt cổng phải do người gõ trực tiếp": Lệnh đang do AI chạy. Người tự gõ trong Terminal của VS Code.
- Cổng trước "mất hiệu lực": Tài liệu của cổng đó đã bị sửa sau khi duyệt. Đọc lại và duyệt lại cổng đó trước.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Chạy python tools/khung.py cong C4. Với từng dòng chưa đạt: nêu nguyên nhân, tệp, cách sửa đề nghị. Chờ tôi đồng ý rồi mới sửa. Thông tin còn thiếu thì hỏi tôi, không tự điền để cổng đạt. Sửa xong chạy lại lệnh trên và báo nguyên văn kết quả. Không chạy lệnh duyệt.
```

**Đạt rồi, chuyển sang**

Bước 31: Thiết kế trường hợp kiểm thử 11-test-cases.md trước khi viết mã. Câu lệnh: /gd5-kiem-thu

## D. Kế hoạch

### Bước 31. Thiết kế trường hợp kiểm thử 11-test-cases.md trước khi viết mã

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd5-kiem-thu
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd5-kiem-thu.txt):
```text
[R] Bạn là kỹ sư kiểm thử, không tham gia viết mã.

[T] Tôi cần danh sách trường hợp kiểm thử lập từ đặc tả, có trước mã nguồn, để mã phải theo test chứ không ngược lại.

[A]
1. Mỗi AC có ít nhất một TC. Mỗi BRule có trường hợp đúng, sai, giá trị biên.
2. Bổ sung nhóm hay bị bỏ sót: ô trống, trùng, ký tự tiếng Việt, số âm, số 0, cuối tháng, cuối năm, dữ liệu lớn, chạy lại hai lần, hai người cùng thao tác, không đủ quyền.
3. Phân cách chạy: Tự động (đơn vị, tích hợp) hoặc Tay. Chạy tay thì ghi các bước.
4. Ứng dụng thay thế cách làm cũ: lấy bộ đối chứng trong hien-trang.md làm TC, kết quả phải khớp.

[I] docs/nghiem-thu.md, docs/03-frd.md, docs/12-an-toan-du-lieu.md, docs/hien-trang.md nếu có.

[O] docs/11-test-cases.md: Mã TC-xx | AC | BRule | Dữ liệu vào | Thao tác | Kết quả mong đợi | Cách chạy | Kết quả; Ma trận AC → TC; Câu hỏi mở; Lịch sử thay đổi.

[C] Cột Cách chạy chỉ ghi "Tự động" hoặc "Tay". Cột Kết quả để trống đến khi chạy thật.

Cuối cùng, liệt kê: (a) AC, BRule chưa có TC; (b) TC cần dữ liệu chưa có; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/11-test-cases.md

**Đạt khi**

- Mỗi AC có TC.
- Có giá trị biên, dữ liệu trống, chạy lại hai lần.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd5-kiem-thu chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/11-test-cases.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 32: Lập kế hoạch triển khai theo hạng mục và hoàn thiện CLAUDE.md. Câu lệnh: /gd5-ke-hoach

### Bước 32. Lập kế hoạch triển khai theo hạng mục và hoàn thiện CLAUDE.md

**Làm gì**

- Ở ô chọn chế độ dưới khung chat, chọn Plan, rồi gửi câu lệnh. Muốn chỉnh thì nhắn tiếp trong Plan. Khi đồng ý, gửi tiếp câu lệnh lưu kế hoạch ở dưới.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd5-ke-hoach
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd5-ke-hoach.txt):
```text
[R] Bạn là lập trình viên cao cấp nhận bàn giao bộ tài liệu đã duyệt, không tự sáng tác nghiệp vụ.

[T] Tôi cần kế hoạch để duyệt trước khi sinh mã.

[A]
1. Chạy python tools/khung.py và python tools/khung.py truy-vet, báo kết quả. Còn cổng trước C5 chưa duyệt thì dừng sau bước 2.
2. Đối chiếu chéo: tên bảng, cột; câu thông báo; màn hình; quy tắc. Liệt kê mâu thuẫn kèm cách xử lý đề nghị.
3. Chia hạng mục HM-xx theo thứ tự phụ thuộc. Mỗi hạng mục đi trọn từ dữ liệu, xử lý đến giao diện, chạy và kiểm thử độc lập, xong trong một phiên. HM-00 là nền tảng: khung dự án, cấu hình, xử lý lỗi, nhật ký. Hạng mục rủi ro cao làm sớm.
4. Mỗi hạng mục: phạm vi mã, tệp tạo hoặc sửa, test sẽ viết, cách tôi tự kiểm tra trong 3–5 bước, điều kiện dừng.
5. Đề nghị nội dung còn thiếu trong CLAUDE.md, giữ dưới 80 dòng.

[I] Toàn bộ docs/ trừ 01-brd.md, 07-data-flow.md; ui/; db/; mã nguồn hiện có; hồ sơ công nghệ. nghiem-thu.md là căn cứ xác định hoàn thành.

[O] Trình bày trong Plan mode: (1) tình trạng tài liệu; (2) mâu thuẫn và cách xử lý; (3) bảng hạng mục: Mã HM-xx | Tên | F, US, MH, AC | Phụ thuộc | Tệp | Trạng thái; (4) chi tiết hạng mục; (5) bổ sung CLAUDE.md. Tôi đồng ý thì lưu vào docs/ke-hoach-trien-khai.md theo mẫu.

[C] Chưa viết mã. Trạng thái chỉ dùng: Chưa làm, Đang làm, Hoàn thành.

Cuối cùng, liệt kê: (a) mã chưa thuộc hạng mục nào; (b) phần là suy luận của bạn; (c) hạng mục có thể vượt một phiên.
```

Sản phẩm: docs/ke-hoach-trien-khai.md

Gửi AI sau khi đồng ý kế hoạch:
```text
Tôi đồng ý kế hoạch. Chỉ làm các việc sau, CHƯA viết mã:
1. Lưu kế hoạch vào docs/ke-hoach-trien-khai.md theo mẫu mau/ke-hoach-trien-khai.md, mọi hạng mục ở trạng thái "Chưa làm".
2. Bổ sung CLAUDE.md phần đã thống nhất, giữ dưới 80 dòng.
3. Ghi lượt này vào docs/prompt-log.md.
4. Chạy python tools/khung.py truy-vet và báo kết quả.
```

**Đạt khi**

- Mọi F, AC thuộc một hạng mục; docs/ke-hoach-trien-khai.md đã lưu.
- Đã chọn chế độ Plan trước khi gửi.
- Mỗi hạng mục có 3–5 bước tự kiểm tra tay.

**Chưa đạt thì**

- Claude chuyển sang viết mã: Nhấn Esc. Hook vẫn chặn vì C5 chưa duyệt.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd5-ke-hoach chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/ke-hoach-trien-khai.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 33: Cổng C5: kế hoạch. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 33. Cổng C5: kế hoạch

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/11-test-cases.md, docs/ke-hoach-trien-khai.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/11-test-cases.md, docs/ke-hoach-trien-khai.md:
1. Kiểm tra không còn TBD, [ĐỀ XUẤT], chỗ chưa điền. Còn thì liệt kê và dừng.
2. Đổi dòng trạng thái thành "> Trạng thái: CHỜ DUYỆT".
3. Chạy python tools/khung.py cong C5 và báo nguyên văn kết quả.
4. Cổng chưa đạt: nêu nguyên nhân từng dòng và cách sửa đề nghị, chờ tôi đồng ý.

Không chạy lệnh duyệt cổng. Không tự điền thông tin còn thiếu để cổng đạt.
```

3. Người gõ trong Terminal: kiểm tra cổng:
```text
python tools\khung.py cong C5
```

4. Người có thẩm quyền gõ: duyệt:
```text
python tools\khung.py duyet C5 --nguoi "Họ tên người duyệt"
```

5. Người gõ: lưu vào Git:
```text
git add .
git commit -m "docs(C5): duyet cong C5"
```

**Đạt khi**

- Kiểm tra báo "Cổng C5 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv".

**Chưa đạt thì**

- Báo còn điểm chưa đạt: Đọc từng dòng báo lỗi, gửi AI câu lệnh sửa ở dưới, rồi làm lại từ việc kiểm tra cổng.
- "Duyệt cổng phải do người gõ trực tiếp": Lệnh đang do AI chạy. Người tự gõ trong Terminal của VS Code.
- Cổng trước "mất hiệu lực": Tài liệu của cổng đó đã bị sửa sau khi duyệt. Đọc lại và duyệt lại cổng đó trước.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Chạy python tools/khung.py cong C5. Với từng dòng chưa đạt: nêu nguyên nhân, tệp, cách sửa đề nghị. Chờ tôi đồng ý rồi mới sửa. Thông tin còn thiếu thì hỏi tôi, không tự điền để cổng đạt. Sửa xong chạy lại lệnh trên và báo nguyên văn kết quả. Không chạy lệnh duyệt.
```

**Đạt rồi, chuyển sang**

Bước 34: Triển khai một hạng mục: test trước, mã sau, build và test đạt. Câu lệnh: /gd6-hang-muc

## E. Xây dựng: lặp lại cho từng hạng mục

### Bước 34. Triển khai một hạng mục: test trước, mã sau, build và test đạt

**Làm gì**

- Mỗi hạng mục một phiên mới (mở hội thoại mới trong khung Claude). Làm theo thứ tự trong kế hoạch, hạng mục nền tảng trước.
- Đọc thay đổi ở khung Source Control của VS Code (Ctrl+Shift+G). Kiểm tra xong thì tự commit, rồi lặp lại bước này với hạng mục kế tiếp.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd6-hang-muc [mã hạng mục, ví dụ HM-02]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd6-hang-muc.txt):
```text
[R] Theo CLAUDE.md.

[T] Triển khai hạng mục [điền: mã hạng mục, ví dụ HM-02] trong docs/ke-hoach-trien-khai.md để tôi chạy thử và tự commit.

[A]
1. Kiểm tra cây làm việc sạch (git status) và toàn bộ test đang đạt. Không đạt thì báo, chưa làm.
2. Nhắc lại phạm vi: F, BRule, MH, AC, test. Đổi trạng thái thành "Đang làm".
3. Cần thay đổi CSDL: tạo script trong db/ và DỪNG, chờ tôi xác nhận đã chạy.
4. Viết test từ AC và TC, gồm trường hợp bị từ chối. Chạy, cho tôi thấy test chưa đạt vì đúng lý do.
5. Viết mã đến khi test đạt. Giao diện dựng từ ui/, giữ nguyên bố cục, nhãn, thông báo.
6. Chạy build và toàn bộ test theo hồ sơ công nghệ, sửa đến khi không lỗi. Cùng một lỗi sửa 3 lần không được thì dừng, báo nguyên nhân đã loại trừ.
7. Đổi trạng thái thành "Hoàn thành". Ghi docs/prompt-log.md.

[I] Kế hoạch, CLAUDE.md, đúng các mục tài liệu liên quan đến hạng mục.

[O] (1) Tệp thay đổi, mỗi tệp một dòng lý do; (2) kết quả build, test (đạt/tổng); (3) bảng AC → test → Đạt/Chưa; (4) chỗ khác bản mẫu và lý do; (5) 3–5 bước tôi kiểm tra tay; (6) nội dung commit đề nghị.

[C] Không làm hạng mục khác. Tài liệu không rõ thì dừng và hỏi.

Tự kiểm: đối chiếu từng thông báo với đặc tả; từng tệp thay đổi có thuộc phạm vi không; test có thật sự kiểm tra quy tắc hay chỉ kiểm tra mã chạy.
```

Sản phẩm: mã nguồn, test

Terminal trong VS Code · sau khi đã kiểm tra:
```text
git status
git diff
git add .
git commit -m "feat(HM-01): mo ta ngan"
```

Khi cần: prompt-chat/phu-tiep-tuc.txt, prompt-chat/phu-dung-lai.txt

**Đạt khi**

- Test chưa đạt trước, đạt sau.
- Build không lỗi, toàn bộ test đạt.
- Tự làm 3–5 bước kiểm tra tay.
- Đọc hết phần thay đổi (git diff), giải thích được.

**Chưa đạt thì**

- Claude dừng, yêu cầu chạy script CSDL: Người chạy script trên CSDL phát triển, rồi nhắn "Đã chạy, tiếp tục".
- Bị chặn ghi mã dù đã duyệt C5: Một tài liệu đã duyệt vừa bị sửa. Chạy python tools\khung.py xem cổng nào mất hiệu lực.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd6-hang-muc chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong mã nguồn, test. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Còn hạng mục chưa làm: lặp lại bước này với mã HM kế tiếp. Hết hạng mục: chuyển sang Bước 35: Cổng C6: hoàn thành xây dựng. Câu lệnh: Lệnh Terminal

### Bước 35. Cổng C6: hoàn thành xây dựng

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Người gõ trong Terminal: kiểm tra cổng:
```text
python tools\khung.py cong C6
```

2. Người có thẩm quyền gõ: duyệt:
```text
python tools\khung.py duyet C6 --nguoi "Họ tên người duyệt"
```

3. Người gõ: lưu vào Git:
```text
git add .
git commit -m "docs(C6): duyet cong C6"
```

**Đạt khi**

- Kiểm tra báo "Cổng C6 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv".

**Chưa đạt thì**

- Báo còn điểm chưa đạt: Đọc từng dòng báo lỗi, gửi AI câu lệnh sửa ở dưới, rồi làm lại từ việc kiểm tra cổng.
- "Duyệt cổng phải do người gõ trực tiếp": Lệnh đang do AI chạy. Người tự gõ trong Terminal của VS Code.
- Cổng trước "mất hiệu lực": Tài liệu của cổng đó đã bị sửa sau khi duyệt. Đọc lại và duyệt lại cổng đó trước.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Chạy python tools/khung.py cong C6. Với từng dòng chưa đạt: nêu nguyên nhân, tệp, cách sửa đề nghị. Chờ tôi đồng ý rồi mới sửa. Thông tin còn thiếu thì hỏi tôi, không tự điền để cổng đạt. Sửa xong chạy lại lệnh trên và báo nguyên văn kết quả. Không chạy lệnh duyệt.
```

**Đạt rồi, chuyển sang**

Bước 36: Rà soát độc lập toàn bộ mã trước nghiệm thu, chỉ nêu phát hiện. Câu lệnh: /gd7-ra-soat

## F. Kiểm chứng

### Bước 36. Rà soát độc lập toàn bộ mã trước nghiệm thu, chỉ nêu phát hiện

**Làm gì**

- Commit hết trước. Mở hội thoại mới; nếu Antigravity đã qua phép thử chặn thì nên rà bằng Antigravity để có mô hình khác với mô hình viết mã.
- Người viết mã không tự rà mã của mình nếu có người khác.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd7-ra-soat [phạm vi, để trống nếu toàn bộ]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd7-ra-soat.txt):
```text
[R] Bạn là người rà soát độc lập, không phải người viết mã này. Dùng tác tử ra-soat-ma và doi-chieu-dac-ta cho hai phần việc riêng.

[T] Tôi cần biết sản phẩm có đúng đặc tả và đủ an toàn để nghiệm thu không.

[A]
1. Dựng từ mã sạch: xóa kết quả build cũ, cài phụ thuộc, build bản phát hành, chạy toàn bộ test. Ghi kết quả từng lệnh.
2. Đối chiếu từng AC với test và mã: Đạt, Chưa đạt, Chưa có test. Nêu test chỉ mang mã AC mà không kiểm tra đúng nội dung.
3. Đối chiếu màn hình với bản mẫu; thông báo với đặc tả.
4. Rà mã theo 8 nhóm (nhóm phân quyền gồm cả đầu ra tự động thiếu khâu người duyệt): chèn lệnh SQL và dữ liệu không tin cậy; kiểm tra hợp lệ ở máy chủ; phân quyền từng điểm vào; xử lý lỗi; mật khẩu và bí mật (có trong mã, cấu hình, nhật ký, lịch sử Git; để chữ rõ; băm yếu; khóa nằm cạnh dữ liệu); giao dịch và ghi trùng; tính đúng của công thức, làm tròn; vượt phạm vi đặc tả.
5. Chạy python tools/khung.py bi-mat và truy-vet.

[I] Phạm vi: [điền: phạm vi, để trống nếu toàn bộ]. Toàn bộ repo, docs/ là căn cứ đối chiếu.

[O] docs/review.md theo mẫu. Bảng phát hiện: # | Nhóm | Tệp:dòng | Phát hiện | Mức | Căn cứ | Quyết định | Lý do | Đã sửa. Ba cột cuối để trống cho người thẩm định.

[C] Chưa sửa mã. Mỗi phát hiện có căn cứ và cách tái hiện; không chắc thì ghi "cần xác minh". Không nêu góp ý về sở thích trình bày.

Cuối cùng, nêu: phần chưa rà được và vì sao; 3 rủi ro lớn nhất nếu đưa vào dùng ngay.
```

Sản phẩm: docs/review.md

**Đạt khi**

- docs/review.md có bảng phát hiện, mỗi phát hiện có tệp:dòng và cách tái hiện.
- Chạy ở phiên mới, không phải phiên đã viết mã.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd7-ra-soat chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/review.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 37: Người thẩm định phát hiện, rồi cho sửa. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 37. Người thẩm định phát hiện, rồi cho sửa

**Làm gì**

- Mở docs/review.md. Với từng phát hiện, tự ghi cột Quyết định (Chấp nhận hoặc Bác bỏ) và Lý do. AI không ghi thay.
- Ghi xong thì gửi câu lệnh dưới đây.

**Câu lệnh**

Gửi AI:
```text
Theo CLAUDE.md. Đọc docs/review.md, chỉ xử lý các phát hiện có Quyết định là "Chấp nhận" và cột Đã sửa chưa ghi "Rồi". Làm từng phát hiện, mức Cao trước:
1. Nguyên nhân là đặc tả thiếu hoặc sai: dừng, báo tôi dùng /gd9-thay-doi.
2. Nguyên nhân là mã: viết test tái hiện, sửa nhỏ nhất, chạy toàn bộ test.
3. Ghi "Rồi" vào cột Đã sửa. Không sửa cột Quyết định, Lý do.

Báo cáo: phát hiện | tệp đã sửa | test | kết quả. Không sửa phát hiện đã bác bỏ.
```

**Đạt khi**

- Mọi dòng có Quyết định và Lý do.
- Phát hiện mức Cao đã chấp nhận có "Rồi" ở cột Đã sửa.

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Bước 38: Đối soát số liệu ứng dụng với nguồn độc lập doi-soat.md. Câu lệnh: /gd7-doi-soat

### Bước 38. Đối soát số liệu ứng dụng với nguồn độc lập doi-soat.md

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd7-doi-soat [chỉ tiêu và nguồn đối chiếu]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd7-doi-soat.txt):
```text
[R] Bạn là chuyên viên kiểm soát số liệu.

[T] Tôi cần chứng minh số liệu ứng dụng đưa ra là đúng trước khi dùng cho báo cáo.

[A]
1. Với mỗi chỉ tiêu: nêu định nghĩa trong đặc tả, đơn vị tính, kỳ, phạm vi (tính cả hay loại bản ghi hủy).
2. Viết cách tính độc lập với ứng dụng: câu SQL hoặc công thức bảng tính, không dùng lại mã của ứng dụng.
3. Đối chiếu ít nhất 3 lát cắt: tổng, theo nhóm, và sau khi cập nhật dữ liệu. Kỳ ít dữ liệu và kỳ nhiều dữ liệu.
4. Lệch: nêu các nguyên nhân có thể, cách kiểm tra từng nguyên nhân. Không điều chỉnh số để khớp.

[I] [điền: chỉ tiêu và nguồn đối chiếu]. docs/03-frd.md (định nghĩa chỉ tiêu), db/03_report.sql, kết quả do tôi cung cấp.

[O] docs/doi-soat.md: Chỉ tiêu | Kỳ | Lát cắt | Giá trị ứng dụng | Giá trị độc lập | Chênh lệch | Khớp | Nguyên nhân.

[C] Ngưỡng chấp nhận chênh lệch do làm tròn phải ghi trong đặc tả; chưa có thì là TBD.

Cuối cùng, liệt kê: (a) chỉ tiêu chưa đối soát được; (b) định nghĩa chưa rõ; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/doi-soat.md

**Đạt khi**

- Cách tính độc lập không dùng lại mã ứng dụng.
- Khớp ở 3 lát cắt; lệch thì có nguyên nhân.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd7-doi-soat chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/doi-soat.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 39: Chạy các trường hợp kiểm thử tay. Câu lệnh: Người làm

### Bước 39. Chạy các trường hợp kiểm thử tay

**Làm gì**

- Mở docs/11-test-cases.md, làm từng dòng có Cách chạy là "Tay", tự ghi Đạt hoặc Chưa đạt vào cột Kết quả.

**Câu lệnh**

Không có câu lệnh, người thực hiện.

**Đạt khi**

- Không còn ô Kết quả trống ở dòng "Tay".

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Bước 40: Cổng C7: kiểm chứng. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 40. Cổng C7: kiểm chứng

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/review.md, docs/doi-soat.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/review.md, docs/doi-soat.md:
1. Kiểm tra không còn TBD, [ĐỀ XUẤT], chỗ chưa điền. Còn thì liệt kê và dừng.
2. Đổi dòng trạng thái thành "> Trạng thái: CHỜ DUYỆT".
3. Chạy python tools/khung.py cong C7 và báo nguyên văn kết quả.
4. Cổng chưa đạt: nêu nguyên nhân từng dòng và cách sửa đề nghị, chờ tôi đồng ý.

Không chạy lệnh duyệt cổng. Không tự điền thông tin còn thiếu để cổng đạt.
```

3. Người gõ trong Terminal: kiểm tra cổng:
```text
python tools\khung.py cong C7
```

4. Người có thẩm quyền gõ: duyệt:
```text
python tools\khung.py duyet C7 --nguoi "Họ tên người duyệt"
```

5. Người gõ: lưu vào Git:
```text
git add .
git commit -m "docs(C7): duyet cong C7"
```

**Đạt khi**

- Kiểm tra báo "Cổng C7 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv".

**Chưa đạt thì**

- Báo còn điểm chưa đạt: Đọc từng dòng báo lỗi, gửi AI câu lệnh sửa ở dưới, rồi làm lại từ việc kiểm tra cổng.
- "Duyệt cổng phải do người gõ trực tiếp": Lệnh đang do AI chạy. Người tự gõ trong Terminal của VS Code.
- Cổng trước "mất hiệu lực": Tài liệu của cổng đó đã bị sửa sau khi duyệt. Đọc lại và duyệt lại cổng đó trước.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Chạy python tools/khung.py cong C7. Với từng dòng chưa đạt: nêu nguyên nhân, tệp, cách sửa đề nghị. Chờ tôi đồng ý rồi mới sửa. Thông tin còn thiếu thì hỏi tôi, không tự điền để cổng đạt. Sửa xong chạy lại lệnh trên và báo nguyên văn kết quả. Không chạy lệnh duyệt.
```

**Đạt rồi, chuyển sang**

Bước 41: Viết hướng dẫn triển khai và vận hành 13-deployment.md, 14-van-hanh.md. Câu lệnh: /gd8-trien-khai

## G. Đưa vào sử dụng trên Windows

### Bước 41. Viết hướng dẫn triển khai và vận hành 13-deployment.md, 14-van-hanh.md

**Làm gì**

- Ghi rõ: Windows Server phiên bản nào, IIS hay Windows Service, tên CSDL dạng chỗ điền.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd8-trien-khai [môi trường đích]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd8-trien-khai.txt):
```text
[R] Bạn là kỹ sư triển khai ứng dụng trong mạng nội bộ.

[T] Tôi cần tài liệu để người không viết mã vẫn cài đặt, kiểm tra, quay lui và vận hành được.

[A]
1. 13-deployment.md: điều kiện máy chủ; các bước đóng gói, cấu hình, cài đặt, mỗi bước có lệnh và kết quả mong đợi; kiểm tra sau cài đặt; cách quay lui về bản trước và điều kiện phải quay lui.
2. Môi trường là Windows: ghi tài khoản chạy ứng dụng, cách nhập mật khẩu và 4 phép thử theo quy-chuan/08-mat-khau-tren-windows.md.
3. Thay đổi CSDL khi nâng cấp: sao lưu trước, script nâng cấp, script quay lui, thời gian ngừng dự kiến do tôi cung cấp.
4. 14-van-hanh.md: người phụ trách; việc hằng ngày, hằng tháng; sao lưu và thử khôi phục; đổi mật khẩu, khóa định kỳ và khi thay người; xem nhật ký; dấu hiệu bất thường; bảng sự cố: Hiện tượng | Kiểm tra | Xử lý | Báo ai; cấp và thu hồi tài khoản.
5. Lập danh sách kiểm tra trước giờ triển khai.

[I] Môi trường: [điền: môi trường đích]. docs/08 hoặc docs/09, docs/12-an-toan-du-lieu.md, hồ sơ công nghệ, cấu hình đóng gói trong repo.

[O] Hai tệp trên theo mẫu.

[C] Bí mật dùng chỗ điền <GIA_TRI>. Lệnh chưa chạy thử ghi "chưa chạy thử". Không tự triển khai.

Cuối cùng, liệt kê: (a) bước chưa thử; (b) thông tin cần bộ phận hạ tầng cung cấp; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/13-deployment.md, docs/14-van-hanh.md

**Đạt khi**

- Mỗi lệnh ghi đã chạy thử hay chưa.
- Có cách quay lui và người quyết định.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd8-trien-khai chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/13-deployment.md, docs/14-van-hanh.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 42: Chuẩn bị máy chủ. Câu lệnh: Lệnh Terminal

### Bước 42. Chuẩn bị máy chủ

**Làm gì**

- Tạo tài khoản Windows riêng cho ứng dụng, quyền tối thiểu.
- Tạo tài khoản CSDL riêng, chỉ có quyền trên các bảng của ứng dụng.
- Web .NET trên IIS: cài .NET Hosting Bundle đúng phiên bản, rồi khởi động lại IIS.

**Câu lệnh**

PowerShell · quản trị, máy chủ:
```text
net stop was /y
net start w3svc
dotnet --list-runtimes
```

**Đạt khi**

- Danh sách có Microsoft.AspNetCore.App đúng phiên bản của ứng dụng.

**Chưa đạt thì**

- Ứng dụng không dùng .NET, IIS: Theo mục Lệnh trong hồ sơ công nghệ; bước tài khoản và mật khẩu giữ nguyên.

**Đạt rồi, chuyển sang**

Bước 43: Sao lưu và chạy script CSDL. Câu lệnh: Lệnh Terminal

### Bước 43. Sao lưu và chạy script CSDL

**Làm gì**

- Sao lưu CSDL và thư mục ứng dụng hiện có. Người chạy script trong db/ theo số thứ tự.
- Không chạy 01_schema.sql (có lệnh xóa bảng) và 02_seed.sql trên CSDL đã có dữ liệu thật.

**Câu lệnh**

PowerShell · máy chủ, khi nâng cấp:
```text
Copy-Item "C:\UngDung\KTSL" "C:\SaoLuu\KTSL-$(Get-Date -Format yyyyMMdd-HHmm)" -Recurse
```

**Đạt khi**

- Đã thử khôi phục bản sao lưu ít nhất một lần.

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Bước 44: Đóng gói và chép lên máy chủ. Câu lệnh: Lệnh Terminal

### Bước 44. Đóng gói và chép lên máy chủ

**Làm gì**

- Ví dụ cho .NET. Công nghệ khác lấy lệnh ở hồ sơ công nghệ. Khi nâng cấp, dừng Application Pool trước khi chép.

**Câu lệnh**

Terminal trong VS Code · máy phát triển:
```text
cd "C:\DuAn\KTSL"
dotnet test
dotnet publish src\KTSL -c Release -o .\publish
python tools\khung.py bi-mat
Select-String -Path .\publish\*.json -Pattern "Password"
```

**Đạt khi**

- Test đạt toàn bộ.
- Lệnh Select-String không trả về giá trị mật khẩu nào.

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Bước 45: Nhập mật khẩu CSDL dạng mã hóa. Câu lệnh: Lệnh Terminal

### Bước 45. Nhập mật khẩu CSDL dạng mã hóa

**Làm gì**

- Mở cửa sổ bằng đúng tài khoản chạy ứng dụng. Mỗi mật khẩu một tên.

**Câu lệnh**

PowerShell · máy chủ:
```text
runas /user:TEN-MIEN\tai-khoan-ung-dung powershell.exe
```

PowerShell · trong cửa sổ vừa mở:
```text
whoami
powershell -ExecutionPolicy Bypass -File C:\TrienKhai\tools\mat-khau.ps1 -Viec Luu -UngDung KTSL -Ten csdl
powershell -ExecutionPolicy Bypass -File C:\TrienKhai\tools\mat-khau.ps1 -Viec Kiem -UngDung KTSL -Ten csdl
```

**Đạt khi**

- whoami đúng tài khoản ứng dụng.
- "Đã mã hóa và lưu", rồi "Giải mã được bằng tài khoản …".

**Chưa đạt thì**

- runas không cho đăng nhập: Tài khoản chưa có quyền đăng nhập tại máy. Quản trị viên cấp tạm, nhập xong thì thu lại.
- Không thấy tệp mat-khau.ps1: Chép tools\mat-khau.ps1 vào C:\TrienKhai\tools và cho tài khoản ứng dụng quyền đọc.

**Đạt rồi, chuyển sang**

Bước 46: Tạo trang trên IIS và khởi động. Câu lệnh: Lệnh Terminal

### Bước 46. Tạo trang trên IIS và khởi động

**Làm gì**

- IIS Manager › Application Pools › Add: tên KTSL, .NET CLR version chọn No Managed Code.
- Advanced Settings: Identity là tài khoản ứng dụng; Load User Profile = True.
- Sites › Add Website: thư mục C:\UngDung\KTSL, chọn pool KTSL, đặt tên miền nội bộ và chứng chỉ HTTPS.
- Cho tài khoản ứng dụng quyền đọc thư mục cài đặt, quyền ghi chỉ ở thư mục nhật ký.

**Câu lệnh**

PowerShell · quản trị, máy chủ:
```text
Import-Module WebAdministration
Get-ItemProperty IIS:\AppPools\KTSL -Name processModel.loadUserProfile
Restart-WebAppPool KTSL
```

**Đạt khi**

- Giá trị loadUserProfile là True.
- Mở được trang bằng trình duyệt từ máy khác.

**Chưa đạt thì**

- Lỗi 500.30, 500.31: Thiếu hoặc sai phiên bản Hosting Bundle. Xem Event Viewer › Application.
- "Chưa có mật khẩu" hoặc "không giải mã được": Mật khẩu nhập bằng tài khoản khác, hoặc Load User Profile đang tắt.

**Đạt rồi, chuyển sang**

Bước 47: Kiểm tra sau cài đặt, sẵn sàng quay lui. Câu lệnh: Người làm

### Bước 47. Kiểm tra sau cài đặt, sẵn sàng quay lui

**Làm gì**

- Làm các thao tác trình diễn trong docs/nghiem-thu.md trên máy chủ, gồm thao tác phải bị từ chối.
- Làm 4 phép thử mật khẩu ở quy-chuan/08-mat-khau-tren-windows.md.
- Lỗi không xử lý được trong thời gian đã định: dừng pool, chép lại bản sao lưu, chạy script quay lui.

**Câu lệnh**

Không có câu lệnh, người thực hiện.

**Đạt khi**

- Mọi thao tác đúng kết quả mong đợi.
- 4 phép thử mật khẩu đạt.

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Bước 48: Soạn kịch bản trình diễn, biên bản nghiệm thu, hướng dẫn người dùng. Câu lệnh: /gd8-ban-giao

### Bước 48. Soạn kịch bản trình diễn, biên bản nghiệm thu, hướng dẫn người dùng

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd8-ban-giao [thành phần dự nghiệm thu, thời lượng]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd8-ban-giao.txt):
```text
[R] Bạn là người chuẩn bị nghiệm thu, trình bày trung thực phần đạt và chưa đạt.

[T] Tôi cần hồ sơ để người dùng tự thao tác, ký nghiệm thu và sử dụng.

[A]
1. Kịch bản trình diễn theo các thao tác trong nghiem-thu.md: dữ liệu, thao tác, kết quả phải thấy, cách xử lý khi lỗi. Có cả thao tác bị từ chối.
2. Dự thảo biên bản: phạm vi, kết quả từng AC, tồn tại và hạn xử lý, kết luận để trống.
3. Hướng dẫn sử dụng theo việc của từng vai trò, tối đa 2 trang mỗi vai trò, dùng đúng tên nút.
4. 5 câu hỏi người dự có thể nêu và ý trả lời có căn cứ.

[I] [điền: thành phần dự nghiệm thu, thời lượng]. docs/nghiem-thu.md, docs/11-test-cases.md (cột Kết quả), docs/review.md, docs/doi-soat.md, docs/10-ui-ux.md.

[O] docs/kich-ban-trinh-dien.md, docs/bien-ban-nghiem-thu.md, docs/huong-dan-su-dung.md.

[C] Không ghi "Đạt" cho AC chưa có kết quả chạy. Người dùng tự thao tác, không dùng AI trong lúc trình diễn.

Cuối cùng, liệt kê: (a) AC chưa có kết quả; (b) giới hạn của sản phẩm; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/bien-ban-nghiem-thu.md

**Đạt khi**

- Chỉ AC đã chạy mới ghi Đạt.
- Có nêu giới hạn của sản phẩm.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd8-ban-giao chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/bien-ban-nghiem-thu.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 49: Người dùng nghiệm thu. Câu lệnh: Người làm

### Bước 49. Người dùng nghiệm thu

**Làm gì**

- Người dùng tự thao tác theo kịch bản, không dùng AI trong lúc trình diễn. Người có thẩm quyền tự ghi kết luận vào biên bản.

**Câu lệnh**

Không có câu lệnh, người thực hiện.

**Đạt khi**

- Biên bản có kết quả từng AC, tồn tại, hạn xử lý, kết luận.

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Bước 50: Cổng C8: nghiệm thu. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 50. Cổng C8: nghiệm thu

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/13-deployment.md, docs/14-van-hanh.md, docs/bien-ban-nghiem-thu.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/13-deployment.md, docs/14-van-hanh.md, docs/bien-ban-nghiem-thu.md:
1. Kiểm tra không còn TBD, [ĐỀ XUẤT], chỗ chưa điền. Còn thì liệt kê và dừng.
2. Đổi dòng trạng thái thành "> Trạng thái: CHỜ DUYỆT".
3. Chạy python tools/khung.py cong C8 và báo nguyên văn kết quả.
4. Cổng chưa đạt: nêu nguyên nhân từng dòng và cách sửa đề nghị, chờ tôi đồng ý.

Không chạy lệnh duyệt cổng. Không tự điền thông tin còn thiếu để cổng đạt.
```

3. Người gõ trong Terminal: kiểm tra cổng:
```text
python tools\khung.py cong C8
```

4. Người có thẩm quyền gõ: duyệt:
```text
python tools\khung.py duyet C8 --nguoi "Họ tên người duyệt"
```

5. Người gõ: lưu vào Git:
```text
git add .
git commit -m "docs(C8): duyet cong C8"
```

**Đạt khi**

- Kiểm tra báo "Cổng C8 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv".

**Chưa đạt thì**

- Báo còn điểm chưa đạt: Đọc từng dòng báo lỗi, gửi AI câu lệnh sửa ở dưới, rồi làm lại từ việc kiểm tra cổng.
- "Duyệt cổng phải do người gõ trực tiếp": Lệnh đang do AI chạy. Người tự gõ trong Terminal của VS Code.
- Cổng trước "mất hiệu lực": Tài liệu của cổng đó đã bị sửa sau khi duyệt. Đọc lại và duyệt lại cổng đó trước.
- Gửi AI câu sau, đạt mới đi tiếp:
```text
Chạy python tools/khung.py cong C8. Với từng dòng chưa đạt: nêu nguyên nhân, tệp, cách sửa đề nghị. Chờ tôi đồng ý rồi mới sửa. Thông tin còn thiếu thì hỏi tôi, không tự điền để cổng đạt. Sửa xong chạy lại lệnh trên và báo nguyên văn kết quả. Không chạy lệnh duyệt.
```

**Đạt rồi, chuyển sang**

Đưa vào vận hành. Có lỗi: làm bước "Khi có lỗi", câu lệnh /gd6-sua-loi. Cần thay đổi: làm bước "Khi có yêu cầu thay đổi", câu lệnh /gd9-thay-doi. Cuối quý: /gd9-tong-ket.

## H. Vận hành

### Bước 51. Khi có lỗi

**Làm gì**

- Ghi đủ 4 thông tin. Ảnh, nhật ký phải che tên máy chủ, tài khoản, dữ liệu khách hàng.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd6-sua-loi [mô tả lỗi: thao tác, dữ liệu vào, mong đợi, thực tế]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd6-sua-loi.txt):
```text
[R] Bạn là kỹ sư gỡ lỗi. Bạn chứng minh nguyên nhân trước khi sửa.

[T] Tôi cần sửa đúng nguyên nhân gốc và không để lỗi tái diễn.

[A]
1. Kiểm tra đủ 4 thông tin: mã hoặc màn hình liên quan, dữ liệu vào, kết quả mong đợi, kết quả thực tế. Thiếu thì hỏi.
2. Xác định loại: mã sai so với đặc tả; đặc tả sai hoặc thiếu (dừng, chuyển /gd9-thay-doi); dữ liệu sai; môi trường, cấu hình.
3. Nêu giả thuyết theo khả năng, kiểm chứng từng giả thuyết bằng lệnh hoặc nhật ký. Ghi giả thuyết đã loại.
4. Viết test tái hiện lỗi, chạy thấy chưa đạt.
5. Sửa nhỏ nhất đủ giải quyết. Chạy toàn bộ test.
6. Tìm chỗ khác có cùng kiểu lỗi, báo danh sách, chưa sửa.

[I] [điền: mô tả lỗi: thao tác, dữ liệu vào, mong đợi, thực tế]. Đặc tả liên quan, mã nguồn, nhật ký đã che thông tin nhạy cảm.

[O] Bảng giả thuyết: Giả thuyết | Cách kiểm | Kết quả. Tệp đã sửa. Một dòng trong docs/so-loi.md: Mã LOI-xx | Ngày | Hiện tượng | Nguyên nhân gốc | Loại | Cách sửa | Test chặn tái diễn.

[C] Không bắt ngoại lệ rồi bỏ qua. Không sửa test để đạt.

Cuối cùng, nêu: dữ liệu đã bị sai do lỗi này hay chưa, cần khắc phục thế nào; các điểm chưa chắc chắn.
```

Sản phẩm: docs/so-loi.md

**Đạt khi**

- Có test tái hiện lỗi.
- Nguyên nhân gốc được chứng minh, không phải phỏng đoán.
- Đã kiểm tra dữ liệu bị sai do lỗi.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd6-sua-loi chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/so-loi.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Sửa xong: người kiểm tra, commit, đưa bản mới lên máy chủ. Nguyên nhân là đặc tả thiếu: chuyển sang bước "Khi có yêu cầu thay đổi".

### Bước 52. Khi có yêu cầu thay đổi

**Làm gì**

- Chọn chế độ Plan. Mỗi yêu cầu một lượt. Đồng ý xong thì duyệt lại các cổng bị ảnh hưởng, rồi quay về phần E.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd9-thay-doi [nội dung thay đổi, người yêu cầu]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd9-thay-doi.txt):
```text
[R] Bạn là người quản lý thay đổi. Đặc tả sửa trước, mã sửa sau.

[T] Tôi cần biết thay đổi này chạm tới đâu trước khi quyết định, và thực hiện mà không làm lệch tài liệu.

[A]
1. Diễn đạt lại yêu cầu, lý do, người yêu cầu. Chưa rõ thì hỏi.
2. Lần theo mã từ nơi thay đổi: nhu cầu → yêu cầu → chức năng → màn hình → bảng → hạng mục → test. Lập bảng tác động: Tệp | Mã | Thay đổi | Cổng phải duyệt lại.
3. Xếp cỡ: Nhỏ (không đổi quy tắc, dữ liệu, quyền); Vừa (đổi quy tắc hoặc màn hình); Lớn (đổi cấu trúc dữ liệu, quyền, tích hợp, hoặc làm tăng mức dự án).
4. Nêu dữ liệu đang có bị ảnh hưởng thế nào, có phải chuyển đổi không; số liệu kỳ trước có thay đổi không.
5. DỪNG chờ tôi quyết định. Được đồng ý thì sửa tài liệu theo thứ tự nguồn trước, dẫn xuất sau; thêm hạng mục HM mới vào kế hoạch; báo các cổng cần duyệt lại. Viết mã bằng /gd6-hang-muc.

[I] [điền: nội dung thay đổi, người yêu cầu]. Toàn bộ docs/, kết quả python tools/khung.py truy-vet.

[O] Bảng tác động, cỡ thay đổi, phương án. Một dòng trong docs/so-thay-doi.md: Mã YC-xx | Ngày | Người yêu cầu | Nội dung | Cỡ | Tác động | Quyết định | Người duyệt | HM.

[C] Không gộp nhiều yêu cầu. Quy định, công thức mới có ngày hiệu lực thì giữ cách tính cũ cho kỳ trước.

Cuối cùng, liệt kê: (a) phần có thể bị ảnh hưởng nhưng chưa chắc; (b) test cũ phải sửa và vì sao; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/so-thay-doi.md

**Đạt khi**

- Bảng tác động đủ tài liệu, mã, test, dữ liệu cũ.
- Đồng ý xong mới sửa đặc tả, rồi mới sửa mã.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd9-thay-doi chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/so-thay-doi.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Duyệt lại các cổng bị ảnh hưởng, rồi quay lại bước triển khai hạng mục với mã HM mới.

### Bước 53. Cuối dự án hoặc cuối quý: rút kinh nghiệm

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd9-tong-ket [kỳ hoặc dự án]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd9-tong-ket.txt):
```text
[R] Bạn là người cải tiến quy trình, kết luận dựa trên sổ ghi chép.

[T] Tôi cần biết điều gì làm mất thời gian, lỗi lọt từ khâu nào, để sửa bộ khung cho dự án sau.

[A]
1. Tính từ sổ ghi chép: số lượt hỏi được chấp nhận, sửa, bỏ; số lỗi theo loại và giai đoạn phát sinh; số thay đổi sau khi duyệt; số lần cổng bị trả lại.
2. Tìm lỗi lặp từ 2 lần. Mỗi lỗi lặp: chỉ ra câu lệnh, mẫu, quy tắc hoặc hook nào phải sửa để chặn.
3. Quy tắc nào trong CLAUDE.md không còn tác dụng thì đề nghị bỏ.
4. Phần nào dùng lại được cho dự án sau: đề nghị đưa vào quy-chuan/.

[I] [điền: kỳ hoặc dự án]. docs/prompt-log.md, docs/so-loi.md, docs/so-thay-doi.md, docs/so-duyet-cong.csv (chỉ đọc), docs/review.md.

[O] docs/tong-ket.md: số liệu; nhận xét; đề nghị sửa: Tệp | Nội dung hiện tại | Nội dung đề nghị | Lý do.

[C] Số liệu chỉ lấy từ sổ. Sổ ghi thiếu thì nói thiếu. Chưa sửa bộ khung khi tôi chưa đồng ý.

Cuối cùng, nêu các nhận xét chưa đủ căn cứ.
```

Sản phẩm: docs/tong-ket.md

**Đạt khi**

- Số liệu lấy từ sổ.
- Đồng ý từng đề nghị sửa bộ khung.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd9-tong-ket chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/tong-ket.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Hết một vòng. Ứng dụng tiếp theo bắt đầu lại từ bước chép bộ khung thành dự án mới.
