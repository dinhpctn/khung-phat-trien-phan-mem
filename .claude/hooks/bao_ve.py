#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hook PreToolUse: chặn trước khi Claude Code ghi tệp hoặc chạy lệnh."""
import datetime, json, os, re, sys
from pathlib import Path

GOC = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2]).resolve()
sys.dont_write_bytecode = True
sys.path.insert(0, str(GOC / "tools"))


THU_MUC_CAM = ("du-lieu-that/", "du-lieu-noi-bo/", "du-lieu-khach-hang/", "secrets/")
VIEC = {}


def ghi_nhat_ky(qd, ly_do=""):
    """Bằng chứng: AI yêu cầu làm gì, hook quyết định thế nào. Không ghi nội dung tệp; che bí mật trong lệnh."""
    if os.environ.get("KHUNG_TU_KIEM") or not VIEC:
        return
    import khung
    t, v = datetime.datetime.now().astimezone(), VIEC.get("tool_input", {})
    dt = v.get("command") or v.get("file_path") or v.get("notebook_path") or ""
    if khung.quet_bi_mat_chu(dt):
        dt = "[đã che: lệnh có bí mật]"
    p = GOC / "nhat-ky"
    p.mkdir(exist_ok=True)
    phien = re.sub(r"\W", "", str(VIEC.get("session_id", "")))[:8] or "khongro"
    with (p / f"ai-{t:%Y-%m}-{phien}.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({"thoi_diem": t.isoformat(timespec="seconds"), "phien": phien, "che_do": VIEC.get("permission_mode", ""),
                            "phan_mem": os.environ.get("KHUNG_PHAN_MEM", "Claude Code"), "cong_cu": VIEC.get("tool_name", ""), "doi_tuong": dt[:300], "quyet_dinh": qd, "ly_do": ly_do}, ensure_ascii=False) + "\n")


def tra(qd, ly_do):
    ghi_nhat_ky({"deny": "chặn", "ask": "hỏi người"}[qd], ly_do)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": qd, "permissionDecisionReason": ly_do}}, ensure_ascii=False))
    sys.exit(0)


CHAN = [
    (r"khung\.py[\"']?\s+duyet", "Duyệt cổng là việc của người, AI không được chạy."),
    (r"mat-khau\.ps1|\.dpapi\b|doc_mat_khau|docMatKhau|\bUnprotect\b|Convert(To|From)-SecureString", "Nhập, đọc mật khẩu là việc của người, AI không được chạy."),
    (r"nhat-ky[/\\]", "Nhật ký là bằng chứng, AI không được tác động bằng lệnh."),
    (r"du-lieu-(that|noi-bo|khach-hang)|(?<![\w-])secrets[/\\]", "Thư mục dữ liệu hạn chế: AI không được truy cập."),
    (r"so-duyet-cong", "Sổ duyệt cổng chỉ do lệnh duyệt của người ghi."),
    (r"--no-verify|core\.hookspath", "Không được bỏ qua kiểm tra trước khi commit."),
    (r"\bgit\b[^|;&\n]*\s(push|reset\s+--hard|clean\s+-\w*f)", "Đẩy mã và xóa lịch sử làm việc do người tự thực hiện."),
    (r"\b(drop\s+(table|user|schema|database)|truncate\s+table)\b", "Lệnh xóa cấu trúc dữ liệu: viết vào script trong db/ để người tự chạy."),
]
HOI = [
    (r"\bgit\b[^|;&\n]*\scommit\b", "Commit cần người xác nhận sau khi đọc diff."),
    (r"\brm\s+-\w*r|remove-item\b[^|;\n]*-recurse|\brmdir\s+/s", "Xóa cả thư mục: cần người xác nhận."),
]


def main():
    d = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    VIEC.update(d)
    ten, v = d.get("tool_name", ""), d.get("tool_input", {})
    if ten in ("Bash", "PowerShell"):
        lenh = v.get("command", "")
        for ds, qd in ((CHAN, "deny"), (HOI, "ask")):
            for rx, ly_do in ds:
                if re.search(rx, lenh, re.I):
                    tra(qd, ly_do)
        return
    tep = v.get("file_path") or v.get("notebook_path")
    if not tep:
        return
    import khung
    khung.GOC = GOC
    try:
        rel = (Path(tep) if Path(tep).is_absolute() else GOC / tep).resolve().relative_to(GOC).as_posix()
    except ValueError:
        rel = None
    if str(tep).lower().endswith(".dpapi"):
        tra("deny", "Tệp mật khẩu đã mã hóa: AI không được truy cập.")
    if rel and rel.startswith(THU_MUC_CAM):
        tra("deny", "Thư mục dữ liệu hạn chế: AI không được truy cập.")
    if ten == "Read":
        if rel and rel.endswith(".md") and (GOC / rel).is_file():
            muc, tran = khung.muc_du_lieu(GOC / rel), khung.TRAN[khung.cau_hinh()[0]["cong_cu_ai"]]
            if muc and muc > tran:
                tra("deny", f"{rel} ở mức dữ liệu {muc}, công cụ AI đã khai chỉ được dùng đến mức {tran}.")
        return
    noi_dung = v.get("content") or v.get("new_string") or v.get("new_source") or ""
    bm = khung.quet_bi_mat_chu(noi_dung, tep)
    if bm:
        tra("deny", f"Nội dung có {bm[0][1]} (dòng {bm[0][0]}). Mật khẩu không được nằm trong mã nguồn hay cấu hình: để trong kho có mã hóa (quy-chuan/03-an-toan-du-lieu.md), trong tài liệu dùng chỗ điền dạng <GIA_TRI>.")
    if rel is None:
        return
    if rel.startswith("nhat-ky/"):
        tra("deny", "Nhật ký là bằng chứng, AI không được sửa.")
    if rel == khung.SO_DUYET:
        tra("deny", "Sổ duyệt cổng chỉ do lệnh duyệt của người ghi.")
    if rel in ("khung.json", "quy-chuan/cong.json", "tools/khung.py", "tools/mat-khau.ps1") or rel.startswith((".claude/settings", ".claude/hooks/", ".agents/hooks", ".githooks/", ".vscode/tasks")):
        tra("ask", "Tệp này là cơ chế kiểm soát của dự án: cần người xác nhận.")
    ch, qc = khung.cau_hinh()
    so, ds = khung.so_duyet(), khung.cac_cong(ch, qc)
    if any(rel == m or rel.startswith(m.rstrip("/") + "/") for m in ch["ma_nguon"]):
        for c in ds:
            tt = khung.tinh_trang(c, ch, so)
            if tt != "đã duyệt":
                tra("deny", f"Chưa được ghi mã nguồn: cổng {c['ma']} ({c['ten']}) {tt}. Hoàn thiện tài liệu, chạy 'python tools/khung.py cong {c['ma']}' rồi báo người duyệt.")
            if c.get("mo_khoa_ma_nguon"):
                break
    for c in ds:
        for t in khung.tai_lieu(c, ch):
            if rel == "docs/" + t and t not in khung.CAP_NHAT_HANG_NGAY and khung.tinh_trang(c, ch, so) == "đã duyệt":
                tra("ask", f"{t} đã duyệt ở cổng {c['ma']}. Sửa sẽ làm mất hiệu lực duyệt; đi theo yêu cầu thay đổi (/gd9-thay-doi).")


if __name__ == "__main__":
    try:
        main()
        ghi_nhat_ky("không can thiệp")
    except SystemExit:
        raise
    except Exception as e:  # hook lỗi thì chặn, không để lọt
        print(f"Hook bảo vệ lỗi: {e}", file=sys.stderr)
        sys.exit(2)
