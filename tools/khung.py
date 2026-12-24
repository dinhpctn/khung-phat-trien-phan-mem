#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra cổng, truy vết, bí mật. Chỉ dùng thư viện chuẩn, Python 3.9 trở lên.

  python tools/khung.py                 Toàn cảnh các cổng của dự án
  python tools/khung.py cong C2         Kiểm tra chi tiết một cổng
  python tools/khung.py truy-vet        Mã chưa được bao phủ, mã lạ
  python tools/khung.py bi-mat          Quét mật khẩu, khóa truy cập trong repo
  python tools/khung.py duyet C2 --nguoi "Họ tên"   NGƯỜI duyệt cổng (gõ tay, AI không được chạy)
  python tools/khung.py tu-kiem         Thử hook bảo vệ có hoạt động không
  python tools/khung.py truoc-commit    Git tự gọi trước khi commit
  python tools/khung.py dong-bo         Sinh .agents/skills (Antigravity) từ .claude/skills
  Thêm --goc <thư mục> để kiểm tra dự án ở thư mục khác.
"""
import csv, datetime, hashlib, json, os, re, subprocess, sys
from pathlib import Path

GOC = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parent.parent)
SO_DUYET = "docs/so-duyet-cong.csv"
COT = ["cong", "ngay", "nguoi", "ma_bam", "ghi_chu"]
CHUA_CHOT = re.compile(r"TBD\s*[–-]\s*cần xác nhận|\[(?:ĐỀ XUẤT|CẦN XÁC NHẬN|CHƯA ĐỦ CƠ SỞ)\]", re.I)
O_TRONG = re.compile(r"\[điền[^\]]*\]", re.I)
TRANG_THAI = re.compile(r"^>\s*Trạng thái:\s*(NHÁP|CHỜ DUYỆT)", re.M | re.I)
MUC_DU_LIEU = re.compile(r"^>\s*Mức dữ liệu:\s*([1-4])\b", re.M)
TRAN = {"cong_cong": 1, "duoc_phe_duyet": 2}  # mức dữ liệu cao nhất được đưa vào công cụ AI
TT_HANG_MUC = ("Chưa làm", "Đang làm", "Hoàn thành")
_CHO = r"(?!<|\[|\{|\$|%|\*|&)"  # chỗ điền, biến môi trường: không tính là bí mật
BI_MAT = [
    ("mật khẩu/khóa ghi thẳng trong mã", re.compile(r"(?<![a-z])(?:\w*_)?(?:password|passwd|pwd|mat_?khau|secret|client_?secret|api[_-]?key|access[_-]?token|token)\b[\"']?\s*[:=]\s*[\"']" + _CHO + r"[^\"'\s]{6,}[\"']", re.I)),
    ("chuỗi kết nối có mật khẩu", re.compile(r"\b(?:password|pwd)\s*=\s*" + _CHO + r"[^;\"'\s()\[\]]{3,}\s*(?:;|\"|')", re.I)),
    ("mật khẩu trong lệnh tạo user", re.compile(r"IDENTIFIED\s+BY\s+\"?" + _CHO + r"\w{3,}", re.I)),
    ("mật khẩu trong tệp cấu hình XML", re.compile(r"key\s*=\s*[\"'][^\"']*(?:password|pwd|secret|apikey)[^\"']*[\"']\s+value\s*=\s*[\"']" + _CHO + r"[^\"']{3,}", re.I)),
    ("mật khẩu trong địa chỉ kết nối", re.compile(r"\w+://[^\s:/@\"']+:" + _CHO + r"[^\s:/@\"']{3,}@", re.I)),
    ("băm mật khẩu bằng thuật toán không phù hợp", re.compile(r"\b(?:md5|sha-?1|sha-?256|sha-?512)\w*\b.{0,40}\b(?:password|passwd|pwd|mat_?khau)\b", re.I)),
    ("khóa riêng", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("khóa dịch vụ", re.compile(r"\b(?:sk-ant-[\w-]{10,}|ghp_\w{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16})")),
]


def doc(p):
    return p.read_text(encoding="utf-8-sig", errors="replace").replace("\r\n", "\n")


def sach(s):
    """Bỏ chú thích HTML: hướng dẫn trong mẫu không tính là nội dung."""
    return re.sub(r"<!--.*?-->", "", s, flags=re.S)


def cau_hinh():
    ch = json.loads(doc(GOC / "khung.json"))
    if ch.get("muc") not in (1, 2, 3):
        sys.exit("khung.json: \"muc\" phải là 1, 2 hoặc 3.")
    if ch.get("cong_cu_ai") not in TRAN:
        sys.exit("khung.json: \"cong_cu_ai\" phải là cong_cong hoặc duoc_phe_duyet.")
    if not isinstance(ch.get("dung_rag_finetune"), bool):
        sys.exit("khung.json: \"dung_rag_finetune\" phải là true hoặc false.")
    for t, ly_do in ch.get("bo_tai_lieu", {}).items():
        if not str(ly_do).strip():
            sys.exit(f"khung.json: bỏ {t} thì phải ghi lý do.")
    return ch, json.loads(doc(QC if (QC := GOC / "quy-chuan/cong.json").exists() else Path(__file__).resolve().parent.parent / "quy-chuan/cong.json"))


def muc_du_lieu(p):
    m = MUC_DU_LIEU.search(sach(doc(p)))
    return int(m.group(1)) if m else None


def cac_cong(ch, qc):
    return [c for c in qc["cong"] if ch["muc"] in c["muc"]]


def tai_lieu(c, ch):
    return [t for t in c["tai_lieu"].get(str(ch["muc"]), []) if t not in ch.get("bo_tai_lieu", {})]


def o_bang(dong):
    return [x.strip().strip("*`") for x in dong.strip().strip("|").split("|")]


def dinh_nghia(ma, s):
    """Mã được cấp trong tài liệu nguồn: ô đầu dòng bảng hoặc tiêu đề mục. Mã 'Hủy' được bỏ qua."""
    kq, huy = set(), set()
    for d in s.split("\n"):
        m = None
        if d.lstrip().startswith("|"):
            o = o_bang(d)
            m = re.fullmatch(rf"{ma}-\d{{1,4}}", o[0])
            if m and "Hủy" in o[1:]:
                huy.add(m.group())
        elif d.startswith("#"):
            m = re.match(rf"#+\s+({ma}-\d{{1,4}})\b", d)
            m = re.search(rf"{ma}-\d{{1,4}}", m.group()) if m else None
        if m:
            kq.add(m.group())
    return kq - huy


def nhac(ma, s):
    return set(re.findall(rf"(?<![\w-]){ma}-\d{{1,4}}(?!\d)", s))


def truy_vet(ch, qc, cong=None):
    loi = []
    for r in qc["truy_vet"]:
        if ch["muc"] not in r["muc"] or (cong and r["cong"] != cong):
            continue
        a, b = GOC / "docs" / r["tu"], GOC / "docs" / r["den"]
        if r["tu"] in ch.get("bo_tai_lieu", {}) or r["den"] in ch.get("bo_tai_lieu", {}):
            continue
        if not (a.exists() and b.exists()):
            if not cong:
                continue
            loi.append(f"Chưa truy vết được {r['ma']}: thiếu {r['tu'] if not a.exists() else r['den']}")
            continue
        co, dung = dinh_nghia(r["ma"], sach(doc(a))), nhac(r["ma"], sach(doc(b)))
        if not co and cong:
            loi.append(f"{r['tu']}: chưa cấp mã {r['ma']}-xx nào")
        for x in sorted(co - dung):
            loi.append(f"{x} ({r['tu']}) chưa có trong {r['den']}")
        for x in sorted(dung - co):
            loi.append(f"{x} trong {r['den']} không có ở {r['tu']} (mã lạ hoặc đã hủy)")
    return loi


CAP_NHAT_HANG_NGAY = ("ke-hoach-trien-khai.md", "11-test-cases.md")


def bo_tien_do(t, s):
    """Trạng thái hạng mục, kết quả chạy test thay đổi hằng ngày: không làm mất hiệu lực duyệt."""
    if t == "ke-hoach-trien-khai.md":
        return re.sub(r"\|\s*(?:" + "|".join(TT_HANG_MUC) + r")\s*(?=\|)", "| * ", sach(s))
    if t == "11-test-cases.md":
        return re.sub(r"\|\s*(?:Đạt|Chưa đạt)?\s*\|[ \t]*$", "| * |", sach(s), flags=re.M)
    return s


def bam(c, ch):
    h = hashlib.sha256()
    for t in tai_lieu(c, ch):
        p = GOC / "docs" / t
        h.update(t.encode() + b"\0" + (bo_tien_do(t, doc(p)).encode() if p.exists() else b"THIEU"))
    return h.hexdigest()[:16]


def so_duyet():
    p = GOC / SO_DUYET
    if not p.exists():
        return {}
    with p.open(encoding="utf-8-sig", newline="") as f:
        return {r["cong"]: r for r in csv.DictReader(f)}  # dòng sau thay dòng trước


def tinh_trang(c, ch, so):
    r = so.get(c["ma"])
    if not r:
        return "chưa duyệt"
    return "đã duyệt" if r["ma_bam"] == bam(c, ch) else "mất hiệu lực"


# Tệp cấu hình ghi giá trị không cần dấu nháy
CAU_HINH_TRAN = re.compile(r"^\s*(?:export\s+)?[\w.-]*(?:password|passwd|pwd|mat_?khau|secret|api[_-]?key|token)[\w.-]*\s*[:=]\s*" + _CHO + r"[^\s#\"']{3,}", re.I)
DUOI_CAU_HINH = (".env", ".yml", ".yaml", ".ini", ".properties", ".toml", ".conf", ".cfg")


def quet_bi_mat_chu(s, tep=""):
    ten_tep = Path(tep).name.lower()
    mau = BI_MAT + ([("mật khẩu để rõ trong tệp cấu hình", CAU_HINH_TRAN)] if ten_tep.endswith(DUOI_CAU_HINH) or ten_tep.startswith(".env") else [])
    return [(i, ten) for i, d in enumerate(s.split("\n"), 1) for ten, rx in mau if rx.search(d)]


def quet_bi_mat(ch):
    bo = set(ch.get("bo_qua_quet_bi_mat", [])) | {".git"}
    kq = []
    for g, ds, fs in os.walk(GOC):
        ds[:] = [d for d in ds if d not in bo]
        for f in fs:
            p = Path(g) / f
            if p.suffix.lower() == ".dpapi":
                kq.append(f"{p.relative_to(GOC).as_posix()} tệp mật khẩu mã hóa nằm trong mã nguồn")
                continue
            if p.stat().st_size > 2_000_000 or b"\0" in p.read_bytes()[:4096]:
                continue
            kq += [f"{p.relative_to(GOC).as_posix()}:{i} {t}" for i, t in quet_bi_mat_chu(doc(p), p.name)]
    return kq


def bang_co_cot(s, cot):
    """Các dòng của mọi bảng Markdown có cột đã nêu, dạng dict."""
    dau, kq = None, []
    for d in s.split("\n"):
        if not d.lstrip().startswith("|"):
            dau = None
            continue
        o = o_bang(d)
        if dau is None:
            dau = o
        elif not all(re.fullmatch(r":?-+:?", x) for x in o) and cot in dau:
            kq.append(dict(zip(dau, o)))
    return kq


def kiem_them(ten, ch):
    D = GOC / "docs"
    if ten == "hang_muc":
        p = D / "ke-hoach-trien-khai.md"
        hm = [r for r in bang_co_cot(sach(doc(p)), "Trạng thái") if re.match(r"HM-\d", next(iter(r.values())))] if p.exists() else []
        if not hm:
            return ["ke-hoach-trien-khai.md: không có hạng mục HM-xx nào"]
        return [f"{next(iter(r.values()))} chưa Hoàn thành ({r['Trạng thái'] or 'trống'})" for r in hm if r["Trạng thái"] != "Hoàn thành"]
    if ten == "test_ac":
        nguon = D / ("dac-ta-gon.md" if ch["muc"] == 1 else "nghiem-thu.md")
        ac = dinh_nghia("AC", sach(doc(nguon))) if nguon.exists() else set()
        if not ac:
            return [f"{nguon.name}: chưa có tiêu chí AC-xx"]
        so = set()
        for t in ch["thu_muc_test"]:
            for p in (GOC / t).rglob("*"):
                if p.is_file() and p.stat().st_size < 2_000_000 and not set(p.parts) & set(ch["bo_qua_quet_bi_mat"]):
                    so |= {int(x) for x in re.findall(r"(?<![A-Za-z])AC[-_]?(\d{1,4})", doc(p))}
        tay = D / "11-test-cases.md"   # tiêu chí kiểm thử tay phải khai rõ và có kết quả
        if tay.exists():
            for r in bang_co_cot(sach(doc(tay)), "Cách chạy"):
                if r["Cách chạy"] == "Tay" and r.get("Kết quả") == "Đạt":
                    so |= {int(x[3:]) for x in nhac("AC", " ".join(r.values()))}
        return [f"{x} chưa có test nào mang mã này" for x in sorted(ac) if int(x[3:]) not in so]
    if ten == "ma_hoa_bi_mat":
        p, loi = D / "12-an-toan-du-lieu.md", []
        if not p.exists():
            return []
        for r in bang_co_cot(sach(doc(p)), "Bảo vệ bằng"):
            loai, cach, khoa = next(iter(r.values())), r["Bảo vệ bằng"].lower(), r.get("Nơi giữ khóa", "")
            if not loai:
                continue
            if not cach or not khoa:
                loi.append(f"12-an-toan-du-lieu.md, {loai}: chưa ghi cách bảo vệ hoặc nơi giữ khóa")
            elif re.search(r"không mã hóa|chữ rõ|plain|base64|user-secrets|\.env|biến môi trường|md5|sha-?1", cach):
                loi.append(f"12-an-toan-du-lieu.md, {loai}: \"{r['Bảo vệ bằng']}\" không phải là mã hóa đạt yêu cầu")
        return loi
    if ten == "nguon_ai":
        if not ch["dung_rag_finetune"]:
            return []
        p, cot = D / "nguon-du-lieu-ai.md", ("Mức dữ liệu", "Người có thẩm quyền duyệt", "Văn bản, ngày")
        ds = [r for r in bang_co_cot(sach(doc(p)), cot[1]) if next(iter(r.values()))] if p.exists() else []
        if not ds:
            return ["Có dùng RAG hoặc fine-tune nhưng docs/nguon-du-lieu-ai.md chưa khai nguồn nào"]
        loi = []
        for r in ds:
            ma, muc = next(iter(r.values())), r.get("Mức dữ liệu", "")
            if any(not r.get(k) or O_TRONG.search(r[k]) for k in cot):
                loi.append(f"nguon-du-lieu-ai.md, {ma}: thiếu mức dữ liệu, người có thẩm quyền hoặc văn bản")
            elif muc not in ("1", "2", "3", "4"):
                loi.append(f"nguon-du-lieu-ai.md, {ma}: mức dữ liệu phải là 1 đến 4")
            elif muc == "4":
                loi.append(f"nguon-du-lieu-ai.md, {ma}: dữ liệu mức 4 không được đưa vào RAG, fine-tune")
            elif ch["cong_cu_ai"] == "cong_cong" and muc != "1":
                loi.append(f"nguon-du-lieu-ai.md, {ma}: dữ liệu mức {muc} không được đưa vào AI công cộng")
        return loi
    if ten == "phat_hien":
        p = D / "review.md"
        if not p.exists():
            return []
        loi = []
        for r in bang_co_cot(sach(doc(p)), "Quyết định"):
            ma = next(iter(r.values()))
            if not ma:
                continue
            if not r["Quyết định"] or not r.get("Lý do"):
                loi.append(f"review.md, phát hiện {ma}: chưa có quyết định hoặc lý do")
            elif r.get("Mức") == "Cao" and r["Quyết định"] == "Chấp nhận" and r.get("Đã sửa") != "Rồi":
                loi.append(f"review.md, phát hiện {ma}: mức Cao đã chấp nhận nhưng chưa sửa")
        return loi
    return []


def kiem_cong(c, ch, qc):
    loi = []
    for t in tai_lieu(c, ch):
        p = GOC / "docs" / t
        if not p.exists():
            loi.append(f"Thiếu docs/{t}")
            continue
        s = sach(doc(p))
        m = TRANG_THAI.search(s)
        if not m:
            loi.append(f"{t}: thiếu dòng \"> Trạng thái: NHÁP\" hoặc \"CHỜ DUYỆT\"")
        elif m.group(1).upper() == "NHÁP":
            loi.append(f"{t}: còn ở trạng thái NHÁP")
        muc, tran = muc_du_lieu(p), TRAN[ch["cong_cu_ai"]]
        if muc is None:
            loi.append(f"{t}: thiếu dòng \"> Mức dữ liệu: 1\" (1 đến 4)")
        elif muc > tran:
            loi.append(f"{t}: mức dữ liệu {muc} vượt mức {tran} được dùng với công cụ AI đã khai")
        for ten, rx in (("điểm chưa chốt", CHUA_CHOT), ("chỗ chưa điền", O_TRONG)):
            n = [i for i, d in enumerate(s.split("\n"), 1) if rx.search(d)]
            if n:
                loi.append(f"{t}: {len(n)} dòng có {ten}")
    loi += truy_vet(ch, qc, c["ma"])
    for k in c.get("kiem", []):
        loi += kiem_them(k, ch)
    return loi


def duyet(c, ch, qc, nguoi, ghi_chu):
    if not sys.stdin.isatty():
        sys.exit("Duyệt cổng phải do người gõ trực tiếp trong cửa sổ lệnh.")
    ds, so = cac_cong(ch, qc), so_duyet()
    for t in ds[:ds.index(c)]:
        if tinh_trang(t, ch, so) != "đã duyệt":
            sys.exit(f"Cổng trước {t['ma']} {tinh_trang(t, ch, so)}. Duyệt theo thứ tự.")
    loi = kiem_cong(c, ch, qc) + ["Bí mật: " + x for x in quet_bi_mat(ch)]
    if loi:
        sys.exit("Chưa đủ điều kiện duyệt:\n  - " + "\n  - ".join(loi))
    print(f"Cổng {c['ma']} – {c['ten']}. Tài liệu: {', '.join(tai_lieu(c, ch)) or '(theo kết quả kiểm tra)'}")
    print(f"Công cụ AI: {ch['cong_cu_ai']}. Mức dữ liệu: " + (", ".join(f"{t} = {muc_du_lieu(GOC / 'docs' / t)}" for t in tai_lieu(c, ch)) or "không có tài liệu mới"))
    if input(f"Tôi đã đọc, xác nhận mức dữ liệu và chịu trách nhiệm. Gõ {c['ma']} để duyệt: ").strip().upper() != c["ma"]:
        sys.exit("Không duyệt.")
    p, moi = GOC / SO_DUYET, not (GOC / SO_DUYET).exists()
    with p.open("a", encoding="utf-8-sig" if moi else "utf-8", newline="") as f:
        w = csv.writer(f)
        if moi:
            w.writerow(COT)
        w.writerow([c["ma"], datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), nguoi, bam(c, ch), ghi_chu])
    print(f"Đã ghi {SO_DUYET}. Hãy commit sổ duyệt cùng tài liệu.")


def truoc_commit():
    """Lớp chặn không phụ thuộc công cụ AI: bí mật, và mã nguồn khi cổng chưa duyệt."""
    r = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z"], capture_output=True, cwd=GOC)
    if r.returncode:
        sys.exit("Không đọc được danh sách tệp chờ commit.")
    tep, loi = [t for t in r.stdout.decode("utf-8").split("\0") if t], []
    ch, qc = cau_hinh()
    for t in tep:
        if t.lower().endswith(".dpapi") or t.startswith(("du-lieu-that/", "du-lieu-noi-bo/", "du-lieu-khach-hang/", "secrets/")):
            loi.append(f"{t}: không được đưa vào Git")
            continue
        nd = subprocess.run(["git", "show", ":" + t], capture_output=True, cwd=GOC).stdout  # đúng bản sẽ commit
        if len(nd) <= 2_000_000 and b"\0" not in nd[:4096]:
            loi += [f"{t}:{i} {x}" for i, x in quet_bi_mat_chu(nd.decode("utf-8", "replace"), t)]
    if any(t == m or t.startswith(m.rstrip("/") + "/") for t in tep for m in ch["ma_nguon"]):
        so = so_duyet()
        for c in cac_cong(ch, qc):
            if tinh_trang(c, ch, so) != "đã duyệt":
                loi.append(f"Có mã nguồn nhưng cổng {c['ma']} ({c['ten']}) {tinh_trang(c, ch, so)}")
            if c.get("mo_khoa_ma_nguon"):
                break
    if loi:
        sys.exit("Không commit được:\n  - " + "\n  - ".join(loi))


def dong_bo():
    dich = GOC / ".agents/skills"
    n = 0
    for p in sorted((GOC / ".claude/skills").glob("*/SKILL.md")):
        _, dau, than = doc(p).split("---\n", 2)
        mo_ta = re.search(r"^description: (.*)$", dau, re.M).group(1).strip().strip('"')
        than = than.replace("$ARGUMENTS", "nội dung người dùng ghi sau tên lệnh")
        than = re.sub(r"Dùng tác tử ra-soat-ma và doi-chieu-dac-ta cho hai phần việc riêng\.", "Đọc .claude/agents/ra-soat-ma.md và .claude/agents/doi-chieu-dac-ta.md, làm lần lượt theo từng vai.", than)
        q = dich / p.parent.name / "SKILL.md"
        q.parent.mkdir(parents=True, exist_ok=True)
        q.write_text(f"---\nname: {p.parent.name}\ndescription: \"{mo_ta}. Chỉ dùng khi người dùng gõ /{p.parent.name}.\"\n---\n<!-- Tệp sinh tự động từ .claude/skills. Sửa ở đó rồi chạy: python tools/khung.py dong-bo -->\n{than}", encoding="utf-8", newline="\n")
        n += 1
    print(f"Đã đồng bộ {n} câu lệnh sang .agents/skills.")


def tu_kiem():
    hook = GOC / ".claude/hooks/bao_ve.py"
    thu = [("ghi mật khẩu vào tệp", {"tool_name": "Write", "tool_input": {"file_path": str(GOC / "ui/thu.txt"), "content": 'password = "' + "Abc" + '12345"'}}, "deny"),
           ("ghi mật khẩu để rõ vào tệp .env", {"tool_name": "Write", "tool_input": {"file_path": str(GOC / "cau-hinh.env"), "content": "DB_PASSWORD=" + "Abc12345"}}, "deny"),
           ("AI tự duyệt cổng", {"tool_name": "Bash", "tool_input": {"command": "python tools/khung.py duyet C2"}}, "deny"),
           ("AI chạy công cụ mật khẩu", {"tool_name": "PowerShell", "tool_input": {"command": "powershell -File tools/mat-khau.ps1 -Viec Kiem"}}, "deny"),
           ("git push", {"tool_name": "PowerShell", "tool_input": {"command": "git push origin main"}}, "deny"),
           ("AI sửa nhật ký", {"tool_name": "Edit", "tool_input": {"file_path": str(GOC / "nhat-ky/ai-thu.jsonl"), "new_string": "x"}}, "deny"),
           ("đọc thư mục dữ liệu khách hàng", {"tool_name": "Read", "tool_input": {"file_path": str(GOC / "du-lieu-khach-hang/a.csv")}}, "deny"),
           ("ghi tài liệu bình thường", {"tool_name": "Write", "tool_input": {"file_path": str(GOC / "docs/ghi-chu.md"), "content": "abc"}}, "")]
    hong = 0
    for ten, d, mong in thu:
        r = subprocess.run([sys.executable, str(hook)], input=json.dumps(d).encode(), capture_output=True, env={**os.environ, "CLAUDE_PROJECT_DIR": str(GOC), "KHUNG_TU_KIEM": "1"})
        ra = r.stdout.decode("utf-8").strip()
        qd = json.loads(ra)["hookSpecificOutput"]["permissionDecision"] if ra else ""
        ok = r.returncode == 0 and qd == mong
        hong += not ok
        print(("ĐẠT   " if ok else "HỎNG  ") + ten + f" → {'chặn' if qd == 'deny' else qd or 'cho qua'}")
    ag = json.loads(doc(GOC / ".agents/hooks.json"))["bao-ve-khung"]["PreToolUse"][0]["hooks"][0]["command"] if (GOC / ".agents/hooks.json").exists() else None
    goi = lambda ten, **a: json.dumps({"conversationId": "x", "toolCall": {"name": ten, "args": a}}).encode()
    for ten, d, mong, noi in [("ghi mật khẩu vào tệp", goi("write_file", Path=str(GOC / "ui/thu.txt"), Content='password = "' + "Abc" + '12345"'), "deny", ""),
                              ("git push, gọi từ thư mục .agents", goi("run_command", CommandLine="git push"), "deny", ".agents"),
                              ("dữ liệu vào hỏng", b"khong phai json", "deny", ""),
                              ("đọc tài liệu bình thường", goi("read_file", Path=str(GOC / "README.md")), "allow", "")] if ag else []:
        r = subprocess.run(ag, shell=True, input=d, capture_output=True, cwd=GOC / noi, env={**os.environ, "KHUNG_TU_KIEM": "1"})
        try:
            qd = json.loads(r.stdout.decode("utf-8"))["decision"]
        except ValueError:
            qd = "không trả lời"
        ok = r.returncode == 0 and qd == mong
        hong += not ok
        print(("ĐẠT   " if ok else "HỎNG  ") + "Antigravity: " + ten + f" → {'chặn' if qd == 'deny' else 'cho qua' if qd == 'allow' else qd}")
    print("Kịch bản hook đúng. Còn phải thử thật trong VS Code, Antigravity: yêu cầu AI tạo src/thu.txt, phải bị chặn." if not hong else "Hook chưa hoạt động đúng.")
    return hong


def main(a):
    for f in (sys.stdout, sys.stderr):
        f.reconfigure(encoding="utf-8")
    if "--goc" in a:
        global GOC
        i = a.index("--goc")
        GOC = Path(a[i + 1]).resolve() if i + 1 < len(a) else GOC
        a = a[:i] + a[i + 2:]
    lenh = a[0] if a else "tong-quan"
    if lenh in ("-h", "--help", "help"):
        print(__doc__); return 0
    if lenh == "tu-kiem":
        return 1 if tu_kiem() else 0
    if lenh == "dong-bo":
        dong_bo(); return 0
    if lenh == "truoc-commit":
        truoc_commit(); return 0
    ch, qc = cau_hinh()
    ds = cac_cong(ch, qc)
    if lenh == "tong-quan":
        so = so_duyet()
        print(f"{ch['ma_ung_dung']} · mức {ch['muc']}\n")
        tiep = None
        for c in ds:
            tt = tinh_trang(c, ch, so)
            print(f"  {c['ma']}  {c['ten']:<32} {tt:<13} {len(kiem_cong(c, ch, qc))} điểm phải xử lý")
            tiep = tiep or (c if tt != "đã duyệt" else None)
        print(f"\nViệc tiếp theo: python tools/khung.py cong {tiep['ma']}" if tiep else "\nMọi cổng đã duyệt.")
        return 0
    if lenh in ("cong", "duyet"):
        c = next((x for x in ds if len(a) > 1 and x["ma"] == a[1].upper()), None)
        if not c:
            sys.exit("Các cổng của dự án này: " + ", ".join(x["ma"] for x in ds))
        if lenh == "duyet":
            lay = lambda k: a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else ""
            if not lay("--nguoi"):
                sys.exit('Thiếu --nguoi "Họ tên".')
            duyet(c, ch, qc, lay("--nguoi"), lay("--ghi-chu")); return 0
        loi = kiem_cong(c, ch, qc)
        print(f"Cổng {c['ma']} – {c['ten']}: " + ("ĐẠT kiểm tra tự động, chờ người duyệt." if not loi else f"CHƯA ĐẠT, {len(loi)} điểm"))
        for x in loi:
            print("  -", x)
        return 1 if loi else 0
    if lenh in ("truy-vet", "bi-mat"):
        kq = truy_vet(ch, qc) if lenh == "truy-vet" else quet_bi_mat(ch)
        for x in kq:
            print("  -", x)
        print(f"{len(kq)} điểm phải xử lý." if kq else "Không phát hiện điểm nào.")
        return 1 if kq else 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
