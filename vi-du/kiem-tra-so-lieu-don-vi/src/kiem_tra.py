"""Kiểm tra số liệu đơn vị gửi về. Đặc tả: docs/dac-ta-gon.md
Chạy: python src/kiem_tra.py <thư mục số liệu> <danh-sach-don-vi.csv> <kỳ YYYY-MM>"""
import csv, re, sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def doc_csv(tep):
    with open(tep, encoding="utf-8-sig", newline="") as f:
        return [{**r, "_tep": Path(tep).name, "_dong": i} for i, r in enumerate(csv.DictReader(f), 2)]


def so(chu):
    """BRule-03: chỉ nhận chữ số viết liền; ô trống, "1.000", số âm đều không hợp lệ."""
    chu = (chu or "").strip()
    return Decimal(chu) if re.fullmatch(r"[0-9]+", chu) else None


def kiem_tra(dong, don_vi, ky):
    """BRule-01 đến BRule-04. Trả về danh sách lỗi (tệp, dòng, lý do)."""
    loi, da_co = [], set()
    for r in dong:
        noi, ma = (r["_tep"], r["_dong"]), (r.get("ma_don_vi") or "").strip()
        if (r.get("ky") or "").strip() != ky:
            loi.append((*noi, f"Sai kỳ {r.get('ky')}"))
            continue
        if ma not in don_vi:
            loi.append((*noi, f"Đơn vị không có trong danh sách {ma}"))
            continue
        if ma in da_co:
            loi.append((*noi, f"Trùng đơn vị {ma}"))
        da_co.add(ma)
        for cot in ("san_luong", "doanh_thu"):
            if so(r.get(cot)) is None:
                loi.append((*noi, f"Số liệu không hợp lệ: {cot} = '{r.get(cot) or ''}'"))
    loi += [("", "", f"Thiếu số liệu của đơn vị {m}") for m in don_vi if m not in da_co]
    return loi


def tong_hop(dong):
    """BRule-05: bình quân gia quyền, không lấy trung bình giá từng đơn vị."""
    sl, dt = sum(so(r["san_luong"]) for r in dong), sum(so(r["doanh_thu"]) for r in dong)
    bq = (dt / sl).quantize(Decimal("0.01"), ROUND_HALF_UP) if sl else None
    return sl, dt, bq


def main(a):
    sys.stdout.reconfigure(encoding="utf-8")
    if len(a) != 3:
        print(__doc__); return 2
    dong = [r for t in sorted(Path(a[0]).glob("*.csv")) for r in doc_csv(t)]
    loi = kiem_tra(dong, [r["ma_don_vi"].strip() for r in doc_csv(a[1])], a[2])
    print(f"Đọc {len(dong)} dòng, {len(loi)} lỗi.")
    for t, d, l in loi:
        print(f"  {t}:{d} {l}" if t else f"  {l}")
    if loi:
        print("Còn lỗi, không xuất số tổng hợp."); return 1
    sl, dt, bq = tong_hop(dong)
    print(f"Tổng sản lượng: {sl} kWh\nTổng doanh thu: {dt} đồng\nGiá bình quân: {bq} đồng/kWh")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
