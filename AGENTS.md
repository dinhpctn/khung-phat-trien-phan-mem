# AGENTS.md

Quy tắc cho tác tử của Antigravity và công cụ AI khác. Nguồn chính là CLAUDE.md, dùng chung một bộ quy tắc.

@[CLAUDE.md](CLAUDE.md)

## Bổ sung khi chạy trong Antigravity
- Nếu chưa thấy nội dung CLAUDE.md ở trên: đọc CLAUDE.md và docs/00-ho-so-du-an.md trước khi làm việc.
- Câu lệnh của bộ khung nằm trong .agents/skills/. Chỉ chạy khi người dùng gõ tên lệnh, không tự gọi.
- Bị hook chặn thì dừng và báo người dùng. Không dùng lệnh dòng lệnh, tác tử con hay công cụ khác để làm việc vừa bị chặn.
- Không sửa .agents/, .claude/, .githooks/, .vscode/, tools/khung.py, khung.json khi chưa được đồng ý.
- Không làm cùng lúc với công cụ AI khác trên cùng thư mục. Trước khi làm: git status phải sạch.
