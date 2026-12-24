// Đọc mật khẩu đã lưu bằng tools/mat-khau.ps1. Chỉ dùng ở máy chủ, chạy trên Windows.
import { execFileSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import path from 'node:path';

const LENH = "$ErrorActionPreference='Stop';" +
  "$s=ConvertTo-SecureString ([IO.File]::ReadAllText($env:TEP_MAT_KHAU).Trim());" +
  "$b=[Runtime.InteropServices.Marshal]::SecureStringToBSTR($s);" +
  "$t=[Runtime.InteropServices.Marshal]::PtrToStringBSTR($b);" +
  "[Console]::Out.Write([Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($t)))";

export function layMatKhau(ungDung, ten) {
  if (process.platform !== 'win32') throw new Error('Chỉ chạy trên Windows.');
  if (![ungDung, ten].every((x) => /^[A-Za-z0-9_-]{1,40}$/.test(x))) throw new Error('Tên ứng dụng hoặc tên mật khẩu không hợp lệ.');
  const tep = path.join(process.env.LOCALAPPDATA, 'MatKhauUngDung', ungDung, `${ten}.dpapi`);
  if (!existsSync(tep)) throw new Error(`Chưa có mật khẩu ${ungDung}/${ten}. Chạy tools/mat-khau.ps1 -Viec Luu.`);
  // PSModulePath của PowerShell 7 làm Windows PowerShell 5.1 không nạp được lệnh mã hóa
  const moi = Object.fromEntries(Object.entries(process.env).filter(([k]) => k.toUpperCase() !== 'PSMODULEPATH'));
  let ra = '';
  try {
    ra = execFileSync('powershell.exe', ['-NoProfile', '-NonInteractive', '-Command', LENH],
      { env: { ...moi, TEP_MAT_KHAU: tep }, timeout: 30000, stdio: ['ignore', 'pipe', 'ignore'], windowsHide: true }).toString();
  } catch { /* báo lỗi chung bên dưới, không kèm nội dung */ }
  if (!ra) throw new Error(`Không giải mã được ${ungDung}/${ten}. Nhập lại bằng đúng tài khoản chạy ứng dụng.`);
  return Buffer.from(ra, 'base64').toString('utf8');
}
