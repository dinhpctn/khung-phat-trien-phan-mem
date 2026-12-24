# Hướng dẫn thực hiện, ứng dụng mức 1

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
| 10 | Khai cấu hình dự án | Câu lệnh điền sẵn trong bước | Dòng đầu kết quả là "KTSL · mức 1". | 11 |
| 11 | Cổng C0: khởi tạo | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C0 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 12 |
| 12 | Viết đặc tả gọn một tệp cho ứng dụng mức 1, thay cho bộ 01–10 | /gd2-dac-ta-gon | Công thức, làm tròn, đơn vị đúng như anh/chị đưa. | 13 |
| 13 | Cổng C2: đặc tả | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C2 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 14 |
| 14 | Lập kế hoạch triển khai theo hạng mục và hoàn thiện CLAUDE.md | /gd5-ke-hoach | Mọi F, AC thuộc một hạng mục; docs/ke-hoach-trien-khai.md đã lưu. | 15 |
| 15 | Cổng C5: kế hoạch | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C5 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 16 |
| 16 | Triển khai một hạng mục: test trước, mã sau, build và test đạt | /gd6-hang-muc | Test chưa đạt trước, đạt sau. | Lặp lại, hết thì 17 |
| 17 | Rà soát độc lập toàn bộ mã trước nghiệm thu, chỉ nêu phát hiện | /gd7-ra-soat | docs/review.md có bảng phát hiện, mỗi phát hiện có tệp:dòng và cách tái hiện. | 18 |
| 18 | Người thẩm định phát hiện, rồi cho sửa | Câu lệnh điền sẵn trong bước | Mọi dòng có Quyết định và Lý do. | 19 |
| 19 | Cổng C7: kiểm chứng | Câu lệnh điền sẵn trong bước | Kiểm tra báo "Cổng C7 – … ĐẠT", và sau lệnh duyệt hiện "Đã ghi docs/so-duyet-cong.csv". | 20 |
| 20 | Đưa công cụ vào dùng | Lệnh Terminal | Kết quả kỳ chạy song song khớp cách làm cũ, hoặc giải thích được chênh lệch. | Xem bước |
| 21 | Khi có lỗi | /gd6-sua-loi | Có test tái hiện lỗi. | Xem bước |
| 22 | Khi có yêu cầu thay đổi | /gd9-thay-doi | Bảng tác động đủ tài liệu, mã, test, dữ liệu cũ. | Xem bước |
| 23 | Cuối dự án hoặc cuối quý: rút kinh nghiệm | /gd9-tong-ket | Số liệu lấy từ sổ. | Xem bước |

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
1. khung.json: ma_ung_dung "KTSL", muc 1, cong_cu_ai "cong_cong", dung_rag_finetune false; bo_tai_lieu chỉ gồm tài liệu tôi đã đồng ý bỏ, có lý do.
2. CLAUDE.md: thay hai chỗ [điền] ở đầu tệp bằng tên ứng dụng và tên tệp hồ sơ công nghệ đã chọn.
Chạy python tools/khung.py và báo kết quả. Không sửa tệp khác.
```

**Đạt khi**

- Dòng đầu kết quả là "KTSL · mức 1".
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

Bước 12: Viết đặc tả gọn một tệp cho ứng dụng mức 1, thay cho bộ 01–10. Câu lệnh: /gd2-dac-ta-gon

## C. Đặc tả và thiết kế

### Bước 12. Viết đặc tả gọn một tệp cho ứng dụng mức 1, thay cho bộ 01–10

**Làm gì**

- Đưa vào: mô tả tệp vào, cách tính, trường hợp phải báo lỗi. Công thức chép nguyên văn từ quy định.

**Câu lệnh**

Gõ trong khung chat VS Code hoặc Antigravity:
```text
/gd2-dac-ta-gon [mô tả yêu cầu hoặc tệp ghi chép]
```

Nội dung câu lệnh (bản dán vào Claude chat kèm bối cảnh: prompt-chat/gd2-dac-ta-gon.txt):
```text
[R] Bạn là kỹ sư kiêm phân tích nghiệp vụ, viết đặc tả ngắn nhưng không để người viết mã phải đoán.

[T] Tôi cần một tệp đặc tả duy nhất, tối đa 3 trang, đủ để sinh mã và nghiệm thu.

[A]
1. Mô tả đầu vào, đầu ra: nguồn, cấu trúc, cột, kiểu, đơn vị tính, ví dụ 3–5 dòng mô phỏng.
2. Liệt kê chức năng F-xx, mỗi chức năng một câu.
3. Liệt kê quy tắc BRule-xx: công thức, điều kiện, cách làm tròn, cách xử lý ô trống, trùng, sai kiểu. Công thức lấy nguyên văn từ tôi, không tự viết lại.
4. Viết tiêu chí AC-xx theo Cho – Khi – Thì, có dữ liệu cụ thể. Mỗi chức năng ít nhất một trường hợp đúng và một trường hợp bị từ chối hoặc cảnh báo.
5. Có dùng tài khoản, mật khẩu không; có thì lưu mã hóa ở đâu theo hồ sơ công nghệ.
6. Nêu phần không làm.

[I] [điền: mô tả yêu cầu hoặc tệp ghi chép], docs/00-ho-so-du-an.md, docs/hien-trang.md nếu có.

[O] docs/dac-ta-gon.md theo mẫu mau/dac-ta-gon.md.

[C] Nếu khi viết thấy ứng dụng vượt mức 1 (nhiều người cùng ghi dữ liệu, có dữ liệu cá nhân, có tích hợp), dừng và đề nghị nâng mức.

Cuối cùng, liệt kê: (a) quy tắc chưa có tiêu chí; (b) trường hợp dữ liệu lỗi chưa quy định; (c) các điểm chưa chắc chắn.
```

Sản phẩm: docs/dac-ta-gon.md

**Đạt khi**

- Công thức, làm tròn, đơn vị đúng như anh/chị đưa.
- Có quy định cho ô trống, trùng, sai kiểu.
- Mỗi F-xx có ít nhất một AC bị từ chối hoặc cảnh báo.
- Tự tính tay lại ít nhất một AC có số.

**Chưa đạt thì**

- Gửi AI câu sau, đạt mới đi tiếp:
```text
Kết quả /gd2-dac-ta-gon chưa đạt:
1. [điền điểm chưa đạt, ở mục nào]
2. [điền điểm chưa đạt, ở mục nào]

Sửa đúng các điểm trên trong docs/dac-ta-gon.md. Giữ nguyên phần khác và mã đã cấp. Thiếu thông tin thì hỏi tôi, không tự đoán. Sửa xong, đối chiếu lại từng điểm và báo điểm nào đã đạt, điểm nào chưa.
```

**Đạt rồi, chuyển sang**

Bước 13: Cổng C2: đặc tả. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 13. Cổng C2: đặc tả

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/dac-ta-gon.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/dac-ta-gon.md:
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

Bước 14: Lập kế hoạch triển khai theo hạng mục và hoàn thiện CLAUDE.md. Câu lệnh: /gd5-ke-hoach

## D. Kế hoạch

### Bước 14. Lập kế hoạch triển khai theo hạng mục và hoàn thiện CLAUDE.md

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

Bước 15: Cổng C5: kế hoạch. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 15. Cổng C5: kế hoạch

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/ke-hoach-trien-khai.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/ke-hoach-trien-khai.md:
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

Bước 16: Triển khai một hạng mục: test trước, mã sau, build và test đạt. Câu lệnh: /gd6-hang-muc

## E. Xây dựng: lặp lại cho từng hạng mục

### Bước 16. Triển khai một hạng mục: test trước, mã sau, build và test đạt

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

Còn hạng mục chưa làm: lặp lại bước này với mã HM kế tiếp. Hết hạng mục: chuyển sang Bước 17: Rà soát độc lập toàn bộ mã trước nghiệm thu, chỉ nêu phát hiện. Câu lệnh: /gd7-ra-soat

## F. Kiểm chứng

### Bước 17. Rà soát độc lập toàn bộ mã trước nghiệm thu, chỉ nêu phát hiện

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

Bước 18: Người thẩm định phát hiện, rồi cho sửa. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 18. Người thẩm định phát hiện, rồi cho sửa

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

Bước 19: Cổng C7: kiểm chứng. Câu lệnh: Câu lệnh điền sẵn trong bước

### Bước 19. Cổng C7: kiểm chứng

**Làm gì**

- Làm lần lượt các việc đánh số ở dưới. AI chỉ rà soát và chuẩn bị; người đọc lại tài liệu và tự duyệt.

**Câu lệnh**

1. Gửi AI: rà soát chéo:
```text
Dùng tác tử ra-soat-dac-ta rà docs/review.md.

Trả về bảng của tác tử, xếp vấn đề chặn việc viết mã lên đầu. Với mỗi vấn đề, đề nghị một câu hỏi ngắn để tôi trả lời. Chưa sửa tệp nào.
```

2. Trả lời các câu hỏi AI nêu, rồi gửi AI: chuyển sang chờ duyệt:
```text
Với các tệp docs/review.md:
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

Bước 20: Đưa công cụ vào dùng. Câu lệnh: Lệnh Terminal

## G. Đưa vào sử dụng trên Windows

### Bước 20. Đưa công cụ vào dùng

**Làm gì**

- Chép phần chạy sang thư mục dùng chung, không chép docs, nhat-ky. Dữ liệu thật để ở thư mục riêng, không nằm trong thư mục dự án.
- Chạy song song với cách làm cũ ít nhất một kỳ, so kết quả rồi mới thay thế.

**Câu lệnh**

Terminal trong VS Code:
```text
robocopy "C:\DuAn\KTSL\src" "C:\UngDung\KTSL\src" /E
```

**Đạt khi**

- Kết quả kỳ chạy song song khớp cách làm cũ, hoặc giải thích được chênh lệch.

**Chưa đạt thì**

- Làm lại phần chưa đạt, chưa sang bước sau.

**Đạt rồi, chuyển sang**

Đưa vào vận hành. Có lỗi: làm bước "Khi có lỗi", câu lệnh /gd6-sua-loi. Cần thay đổi: làm bước "Khi có yêu cầu thay đổi", câu lệnh /gd9-thay-doi. Cuối quý: /gd9-tong-ket.

## H. Vận hành

### Bước 21. Khi có lỗi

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

### Bước 22. Khi có yêu cầu thay đổi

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

### Bước 23. Cuối dự án hoặc cuối quý: rút kinh nghiệm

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
