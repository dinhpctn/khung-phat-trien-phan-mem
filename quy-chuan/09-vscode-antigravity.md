# Lập trình bằng VS Code và Antigravity

## Chọn công cụ cho từng việc
| Việc | Công cụ chính | Lý do |
|---|---|---|
| Soạn, sửa tài liệu, kế hoạch, viết mã theo hạng mục | VS Code + tiện ích Claude Code | Đủ câu lệnh, tác tử, quyền, hook lỗi thì chặn |
| Rà soát độc lập ở giai đoạn 7 | Tác tử của Antigravity | Mô hình khác với mô hình đã viết mã, dễ phát hiện điểm bị bỏ sót |
| Dựng, xem thử bản mẫu giao diện ui/ | Antigravity hoặc VS Code | Dữ liệu mô phỏng, chưa đụng mã nguồn |
| Sửa tay, đọc diff, gỡ lỗi, commit | VS Code hoặc Antigravity IDE | Người làm |

Tiện ích Claude Code cũng cài được trong Antigravity IDE. Khi đó Claude vẫn theo .claude/, còn tác tử của Antigravity theo .agents/.

## Mỗi thời điểm một tác tử
1. Không để Claude Code và Antigravity cùng sửa một thư mục.
2. Trước khi đổi công cụ: commit hoặc hoàn tác hết, `git status` sạch, ghi mục cuối docs/prompt-log.md.
3. Công cụ sau bắt đầu bằng câu lệnh "Tiếp tục việc dở ở phiên mới".

## Tệp dùng chung
| Nội dung | Claude Code đọc | Antigravity đọc | Sửa ở đâu |
|---|---|---|---|
| Quy tắc | CLAUDE.md | AGENTS.md (dẫn về CLAUDE.md) | CLAUDE.md |
| Câu lệnh /gd… | .claude/skills/ | .agents/skills/ | .claude/skills/, rồi chạy `python tools/khung.py dong-bo` |
| Hook bảo vệ | .claude/settings.json | .agents/hooks.json | .claude/hooks/bao_ve.py (dùng chung) |
| Cổng, sổ duyệt, nhật ký | tools/khung.py | tools/khung.py | – |

## Khác biệt phải nhớ
| Điểm | Claude Code | Antigravity |
|---|---|---|
| Khi hook không chạy được | Hook viết để chặn khi lỗi; máy thiếu Python thì không chạy | Bỏ qua hook và cho làm tiếp |
| Điều kiện để hook có hiệu lực | Tin cậy thư mục | Tin cậy mọi thư mục của dự án; ở Restricted Mode hook bị tắt |
| Quyền đọc, chạy lệnh | .claude/settings.json đi cùng repo | Đặt trong Settings của từng máy, không đi cùng repo |
| Chặn đọc thư mục cấm khi tìm kiếm | Có quy tắc deny | Chỉ chặn công cụ đọc tệp và lệnh |

Vì vậy với Antigravity: chọn chế độ quyền **Request Review**, không dùng Turbo; phép thử chặn tệp src/thu.txt là bắt buộc trên từng máy và sau mỗi lần cập nhật phần mềm.

## Lớp chặn không phụ thuộc công cụ
`.githooks/pre-commit` chạy khi người hoặc AI commit từ bất kỳ phần mềm nào. Chặn: mật khẩu, tệp .dpapi, thư mục dữ liệu hạn chế, mã nguồn khi cổng chưa duyệt. Bật một lần trên mỗi máy, mỗi bản sao repo:

    git config core.hooksPath .githooks

Người vẫn có thể cố ý bỏ qua kiểm tra này. Repo dùng chung cần thêm kiểm tra ở máy chủ Git.

## Dữ liệu
- Antigravity và Claude Code là hai dịch vụ AI khác nhau. Mỗi dịch vụ cần được đơn vị phê duyệt riêng; chưa có thì cả hai là AI công cộng, chỉ dùng dữ liệu mức 1.
- .vscode/settings.json tắt việc tự gửi đoạn đang bôi đen và tên tệp đang mở cho Claude Code. Kiểm tra lại ở User Settings.
- Gợi ý mã khi gõ (tab, autocomplete) của Antigravity và tiện ích AI khác cũng gửi nội dung tệp đang mở ra ngoài. Không mở tệp dữ liệu thật trong cửa sổ có bật các tính năng này.

## Tác vụ có sẵn
Terminal › Run Task: Khung: dự án đang ở đâu · kiểm tra một cổng · NGƯỜI duyệt cổng · truy vết · quét mật khẩu · tự kiểm lớp chặn · đồng bộ câu lệnh sang Antigravity.
