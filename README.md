# Bộ khung phát triển phần mềm dùng chung với Claude

Phiên bản 1.6 (23/12/2026): mỗi bước ghi rõ làm gì, câu lệnh, thế nào là đạt, chưa đạt thì làm gì, chuyển bước nào; tách hướng dẫn theo 3 mức.

Phiên bản 1.5 (23/12/2026): định hướng VS Code và Antigravity; thêm AGENTS.md, .agents/, .vscode/, .githooks/ và quy-chuan/09-vscode-antigravity.md.

Phiên bản 1.4 (23/12/2026): thêm HUONG-DAN-TUNG-BUOC.md và prompt-chat/ gồm câu lệnh hoàn chỉnh để sao chép.

Phiên bản 1.3 (23/12/2026): chốt môi trường Windows; thêm tools/mat-khau.ps1 nhập mật khẩu mã hóa và mã mẫu đọc cho .NET, Python, Node.js.

Phiên bản 1.2 (23/12/2026): mật khẩu không nằm trong mã nguồn và phải được mã hóa hoặc băm; bỏ user-secrets, .env, biến môi trường khỏi cách lưu được chấp nhận.

Phiên bản 1.1 (23/12/2026): chốt ngưỡng phân mức; tách dữ liệu khỏi AI công cộng, sổ thẩm quyền RAG/fine-tune, khâu người duyệt đầu ra tự động, nhật ký tự động.

Dùng cho mọi ứng dụng nội bộ. Kế thừa phương pháp đặc tả trước, mã sau của tài liệu thực hành Quản lý tài sản văn phòng (12/2026).

## Cấu trúc
| Lớp | Tệp | Khi đổi ứng dụng |
|---|---|---|
| Lõi | CLAUDE.md, AGENTS.md, .claude/, .agents/, .vscode/, .githooks/, mau/, quy-chuan/, tools/ | Giữ nguyên |
| Hồ sơ công nghệ | quy-chuan/cong-nghe/*.md | Chọn một, hoặc viết mới từ _mau.md |
| Hồ sơ dự án | khung.json, docs/00-ho-so-du-an.md | Viết riêng cho từng ứng dụng |

## Bắt đầu một ứng dụng mới
Làm theo **HUONG-DAN-MUC-1.md**, **-2** hoặc **-3**, theo mức của ứng dụng. Tóm tắt:

1. Chép toàn bộ thư mục này (trừ vi-du/) thành thư mục dự án mới, gồm cả thư mục ẩn. Chạy `git init`, `git config core.hooksPath .githooks`.
2. Cần Python 3.9 trở lên, gọi được bằng lệnh `python`. Chạy `python tools/khung.py tu-kiem`: phải ĐẠT cả 12 dòng.
3. Mở thư mục bằng VS Code (tiện ích Claude Code), chọn tin cậy, yêu cầu AI tạo src/thu.txt: phải bị chặn. Dùng Antigravity thì thử lại trong Antigravity.
4. Gõ `/gd0-khoi-tao <ý tưởng>`. Trả lời câu hỏi, nhận hồ sơ dự án và mức quản lý.
5. Điền các chỗ [điền] trong CLAUDE.md, sửa khung.json. Để `cong_cu_ai` là `cong_cong` cho đến khi có văn bản phê duyệt công cụ.
6. Kiểm tra và duyệt cổng: `python tools/khung.py cong C0`, rồi người có thẩm quyền chạy `python tools/khung.py duyet C0 --nguoi "Họ tên"`.
7. Làm tiếp theo thứ tự lệnh /gd1 … /gd8. `python tools/khung.py` cho biết đang ở đâu.

## Mật khẩu trên Windows
Người nhập bằng `tools\mat-khau.ps1`, dưới đúng tài khoản chạy ứng dụng. Các bước, IIS, phép thử: quy-chuan/08-mat-khau-tren-windows.md.

## Dự án đã có mã nguồn
Chép .claude, mau, quy-chuan, tools, khung.json, CLAUDE.md vào repo; sửa ma_nguon, thu_muc_test. Bắt đầu bằng `/gd0-hien-trang`, rồi `/gd0-khoi-tao`. Repo đã có .claude/settings.json hoặc CLAUDE.md thì gộp, không ghi đè.

## Giới hạn của cơ chế kiểm soát
- Hook chỉ kiểm tra khi Claude ghi tệp bằng công cụ sửa tệp và khi chạy lệnh có mẫu nguy hiểm đã khai. Lệnh dòng lệnh vẫn có thể ghi tệp theo cách khác. Người đọc diff trước khi commit là chốt cuối.
- Antigravity bỏ qua hook bị lỗi. Phải thử thật trên từng máy; lớp chặn ở Git là lớp dự phòng.
- Máy không có lệnh `python` thì hook không chạy, chỉ còn các quy tắc deny, ask trong settings.json. Vì vậy bước 2, 3 là bắt buộc.
- Kiểm tra truy vết chỉ xác nhận mã có được nhắc tới, không xác nhận nội dung đúng.
- Chặn đọc theo mức dữ liệu áp dụng cho công cụ Read. Tìm kiếm trong tệp (Grep) và lệnh dòng lệnh có thể đọc tài liệu .md vượt mức: dữ liệu mức 3, 4 phải để ngoài thư mục dự án.
- Mức dữ liệu do người khai và xác nhận. Khai sai thì công cụ không phát hiện được.
- Quét bí mật theo mẫu, không bắt được mọi cách viết và không quét lịch sử Git.
- Công cụ kiểm tra tài liệu có ghi cơ chế mã hóa, không kiểm tra được máy chủ có thực sự làm vậy. Rà soát C7 phải thử.
- Sổ duyệt là tệp văn bản, ai có quyền ghi repo đều sửa được. Cần giá trị pháp lý thì vẫn ký văn bản.

## Ví dụ
vi-du/kiem-tra-so-lieu-don-vi: ứng dụng mức 1 đi đủ 4 cổng, có mã, test, phát hiện khi rà soát và yêu cầu thay đổi. Dữ liệu mô phỏng.

    python tools/khung.py --goc vi-du/kiem-tra-so-lieu-don-vi
