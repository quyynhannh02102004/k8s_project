$key = "D:\WorkSpace\tpbank-project\ssh-key-2026-11-27.key"

# Xóa quyền kế thừa
icacls $key /inheritance:r

# Chỉ cấp quyền đọc cho tài khoản hiện tại
icacls $key /grant:r "$($env:USERNAME):(R)"

# Xóa quyền truy cập của các nhóm khác
icacls $key /remove "NT AUTHORITY\Authenticated Users"
icacls $key /remove "BUILTIN\Users"

# Kết nối SSH tới Oracle VM
ssh -i $key ubuntu@129.221.135.39