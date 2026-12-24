"""Đọc mật khẩu đã lưu bằng tools/mat-khau.ps1. Chỉ dùng thư viện chuẩn, chạy trên Windows."""
import base64, os, re, subprocess, sys

_LENH = ("$ErrorActionPreference='Stop';"
         "$s=ConvertTo-SecureString ([IO.File]::ReadAllText($env:TEP_MAT_KHAU).Trim());"
         "$b=[Runtime.InteropServices.Marshal]::SecureStringToBSTR($s);"
         "$t=[Runtime.InteropServices.Marshal]::PtrToStringBSTR($b);"
         "[Console]::Out.Write([Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($t)))")


def lay_mat_khau(ung_dung, ten):
    if sys.platform != "win32":
        raise RuntimeError("Chỉ chạy trên Windows.")
    if not all(re.fullmatch(r"[A-Za-z0-9_-]{1,40}", x) for x in (ung_dung, ten)):
        raise ValueError("Tên ứng dụng hoặc tên mật khẩu không hợp lệ.")
    tep = os.path.join(os.environ["LOCALAPPDATA"], "MatKhauUngDung", ung_dung, ten + ".dpapi")
    if not os.path.isfile(tep):
        raise RuntimeError(f"Chưa có mật khẩu {ung_dung}/{ten}. Chạy tools/mat-khau.ps1 -Viec Luu.")
    r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", _LENH],
                       capture_output=True, env={**{k: v for k, v in os.environ.items() if k.upper() != "PSMODULEPATH"}, "TEP_MAT_KHAU": tep}, timeout=30)
    if r.returncode or not r.stdout:
        raise RuntimeError(f"Không giải mã được {ung_dung}/{ten}. Nhập lại bằng đúng tài khoản chạy ứng dụng.")
    return base64.b64decode(r.stdout).decode("utf-8")
