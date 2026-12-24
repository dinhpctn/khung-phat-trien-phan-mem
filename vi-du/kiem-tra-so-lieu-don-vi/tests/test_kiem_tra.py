import sys, unittest
from decimal import Decimal
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from kiem_tra import kiem_tra, tong_hop, main

KY, DV = "2026-11", ["DV01", "DV02"]


def d(ma, sl="1000", dt="2000000", ky=KY, i=2):
    return {"ma_don_vi": ma, "ky": ky, "san_luong": sl, "doanh_thu": dt, "_tep": "a.csv", "_dong": i}


class T(unittest.TestCase):
    def test_AC01_binh_quan_gia_quyen(self):
        ds = [d("DV01"), d("DV02", "3000", "5400000")]
        self.assertEqual(kiem_tra(ds, DV, KY), [])
        self.assertEqual(tong_hop(ds), (Decimal(4000), Decimal(7400000), Decimal("1850.00")))

    def test_AC02_thieu_don_vi(self):
        self.assertEqual(kiem_tra([d("DV01")], DV, KY), [("", "", "Thiếu số liệu của đơn vị DV02")])

    def test_AC02_con_loi_khong_xuat_tong(self):
        import contextlib, io, tempfile
        with tempfile.TemporaryDirectory() as t:
            Path(t, "sl").mkdir()
            Path(t, "sl/a.csv").write_text("ma_don_vi,ky,san_luong,doanh_thu\nDV01,2026-11,1,1\n", encoding="utf-8")
            Path(t, "dv.csv").write_text("ma_don_vi,ten\nDV01,A\nDV02,B\n", encoding="utf-8")
            ra = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
            with contextlib.redirect_stdout(ra):
                ma = main([t + "/sl", t + "/dv.csv", KY])
            ra.seek(0); chu = ra.read()
        self.assertEqual(ma, 1)
        self.assertNotIn("Tổng", chu)

    def test_AC03_trung(self):
        self.assertEqual(kiem_tra([d("DV01"), d("DV01", i=3), d("DV02", i=4)], DV, KY), [("a.csv", 3, "Trùng đơn vị DV01")])

    def test_AC04_o_trong_am_chu(self):
        for x in ("", None, "-5", "abc", "NaN", "1.000", "1,000"):
            loi = kiem_tra([d("DV01"), d("DV02", x, i=3)], DV, KY)
            self.assertEqual(len(loi), 1, x)
            self.assertEqual(loi[0][:2], ("a.csv", 3))
            self.assertIn("Số liệu không hợp lệ", loi[0][2])

    def test_AC05_ngoai_danh_sach(self):
        self.assertEqual(kiem_tra([d("DV01"), d("DV02"), d("DV99", i=4)], DV, KY), [("a.csv", 4, "Đơn vị không có trong danh sách DV99")])

    def test_AC06_sai_ky(self):
        self.assertEqual(kiem_tra([d("DV01"), d("DV02"), d("DV01", ky="2026-10", i=4)], DV, KY), [("a.csv", 4, "Sai kỳ 2026-10")])


if __name__ == "__main__":
    unittest.main()
