<#
Lưu mật khẩu của ứng dụng dạng mã hóa trên Windows (DPAPI, theo tài khoản đang đăng nhập).
NGƯỜI chạy, bằng đúng tài khoản Windows sẽ chạy ứng dụng. AI không được chạy.

  powershell -ExecutionPolicy Bypass -File tools\mat-khau.ps1 -Viec Luu  -UngDung KTSL -Ten csdl
  powershell -ExecutionPolicy Bypass -File tools\mat-khau.ps1 -Viec Kiem -UngDung KTSL -Ten csdl
  powershell -ExecutionPolicy Bypass -File tools\mat-khau.ps1 -Viec Xoa  -UngDung KTSL -Ten csdl

Tệp nằm ở %LOCALAPPDATA%\MatKhauUngDung\<UngDung>\<Ten>.dpapi, ngoài mã nguồn.
#>
param(
  [Parameter(Mandatory = $true)][ValidateSet('Luu', 'Kiem', 'Xoa')][string]$Viec,
  [Parameter(Mandatory = $true)][ValidatePattern('^[A-Za-z0-9_-]{1,40}$')][string]$UngDung,
  [Parameter(Mandatory = $true)][ValidatePattern('^[A-Za-z0-9_-]{1,40}$')][string]$Ten
)
$ErrorActionPreference = 'Stop'
if ([Environment]::OSVersion.Platform -ne 'Win32NT') { Write-Host 'Chỉ chạy trên Windows: hệ điều hành khác không có DPAPI, mật khẩu sẽ không được mã hóa.'; exit 2 }

$tep = [IO.Path]::Combine([Environment]::GetFolderPath('LocalApplicationData'), 'MatKhauUngDung', $UngDung, "$Ten.dpapi")
$ai = [Environment]::UserName

function Doc-ChuRo([Security.SecureString]$s) {
  $b = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($s)
  try { [Runtime.InteropServices.Marshal]::PtrToStringBSTR($b) } finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($b) }
}

if ($Viec -eq 'Luu') {
  $a = Read-Host "Mật khẩu cho $UngDung/$Ten (tài khoản Windows: $ai)" -AsSecureString
  $b = Read-Host 'Nhập lại' -AsSecureString
  if ($a.Length -eq 0) { Write-Host 'Mật khẩu trống, không lưu.'; exit 1 }
  if ((Doc-ChuRo $a) -cne (Doc-ChuRo $b)) { Write-Host 'Hai lần nhập không giống nhau, không lưu.'; exit 1 }
  New-Item -ItemType Directory -Force -Path ([IO.Path]::GetDirectoryName($tep)) | Out-Null
  [IO.File]::WriteAllText($tep, (ConvertFrom-SecureString $a))
  Write-Host "Đã mã hóa và lưu: $tep"
  Write-Host "Chỉ tài khoản $ai trên máy này giải mã được."
}
elseif ($Viec -eq 'Kiem') {
  if (-not (Test-Path -LiteralPath $tep)) { Write-Host "Chưa có mật khẩu: $tep"; exit 1 }
  try { $s = ConvertTo-SecureString ([IO.File]::ReadAllText($tep).Trim()) }
  catch { Write-Host "Tài khoản $ai không giải mã được tệp này. Đăng nhập đúng tài khoản chạy ứng dụng, hoặc nhập lại."; exit 1 }
  Write-Host "Giải mã được bằng tài khoản $ai. Không hiển thị mật khẩu."
}
else {
  if (Test-Path -LiteralPath $tep) { Remove-Item -LiteralPath $tep; Write-Host "Đã xóa: $tep" } else { Write-Host 'Không có gì để xóa.' }
}
