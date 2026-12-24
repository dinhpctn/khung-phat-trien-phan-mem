using System;
using System.IO;
using System.Security.Cryptography;
using System.Text;
using System.Text.RegularExpressions;

/// <summary>Đọc mật khẩu đã lưu bằng tools/mat-khau.ps1. Cần gói System.Security.Cryptography.ProtectedData.</summary>
public static class DocMatKhau
{
    public static string Lay(string ungDung, string ten)
    {
        foreach (var x in new[] { ungDung, ten })
            if (!Regex.IsMatch(x, @"\A[A-Za-z0-9_-]{1,40}\z")) throw new ArgumentException("Tên ứng dụng hoặc tên mật khẩu không hợp lệ.");
        var tep = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "MatKhauUngDung", ungDung, ten + ".dpapi");
        if (!File.Exists(tep))
            throw new InvalidOperationException($"Chưa có mật khẩu {ungDung}/{ten} cho tài khoản {Environment.UserName}. Chạy tools/mat-khau.ps1 -Viec Luu.");
        try
        {
            var ro = ProtectedData.Unprotect(Convert.FromHexString(File.ReadAllText(tep).Trim()), null, DataProtectionScope.CurrentUser);
            return Encoding.Unicode.GetString(ro);
        }
        catch (Exception e) when (e is CryptographicException or FormatException)
        {
            throw new InvalidOperationException($"Tài khoản {Environment.UserName} không giải mã được {ungDung}/{ten}. Nhập lại bằng đúng tài khoản chạy ứng dụng.");
        }
    }
}

// Program.cs:
//   var ck = new OracleConnectionStringBuilder(builder.Configuration.GetConnectionString("CSDL"))  // không chứa mật khẩu
//   { Password = DocMatKhau.Lay("UNGDUNG", "csdl") };
//   builder.Services.AddDbContext<AppDbContext>(o => o.UseOracle(ck.ConnectionString));
