# Gỡ cài đặt Atlas PC Agent (quyền người dùng thường, không cần Admin).
$ErrorActionPreference = "Continue"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$ProgramDir = Join-Path $env:LOCALAPPDATA "AtlasPC"
$DefaultWorkspaceDir = Join-Path $env:USERPROFILE "AtlasPC-Workspace"
$Removed = @()
$Kept = @()

Write-Host "=============================================="
Write-Host "  Gỡ cài đặt Atlas PC Agent"
Write-Host "=============================================="
Write-Host "Chương trình sẽ:"
Write-Host "  - Dừng Atlas PC đang chạy (nếu có)"
Write-Host "  - Gỡ tự chạy cùng Windows và lối tắt trên màn hình"
Write-Host "  - Xóa chương trình, cấu hình và ghép nối trong: $ProgramDir"
Write-Host "  - Hỏi riêng trước khi xóa thư mục làm việc / file quay màn hình"
Write-Host ""
$Confirm = Read-Host "Tiếp tục gỡ cài đặt? (y/n)"
if ($Confirm -ne "y") {
    Write-Host "Đã hủy, không xóa gì cả."
    Read-Host "Nhấn Enter để đóng"
    exit 0
}

# --- 1. Dừng agent đang chạy ---
Write-Host ""
Write-Host "==> Bước 1/4: Dừng Atlas PC đang chạy"
$StoppedCount = 0
try {
    $Procs = Get-CimInstance Win32_Process -Filter "Name='pythonw.exe' OR Name='python.exe'" -ErrorAction SilentlyContinue
    foreach ($Proc in $Procs) {
        if ($Proc.CommandLine -and $Proc.CommandLine -like "*$ProgramDir*agent.py*") {
            Stop-Process -Id $Proc.ProcessId -Force -ErrorAction SilentlyContinue
            $StoppedCount++
        }
    }
} catch {
    Write-Host "    [!] Không liệt kê được tiến trình đang chạy ($($_.Exception.Message)). Nếu thẻ Atlas PC còn hiện, hãy bấm nút Dừng trên thẻ rồi chạy lại file gỡ này."
}
if ($StoppedCount -gt 0) {
    Start-Sleep -Seconds 2
    Write-Host "    [OK] Đã dừng $StoppedCount tiến trình Atlas PC."
    $Removed += "Tiến trình Atlas PC đang chạy"
} else {
    Write-Host "    [OK] Atlas PC không đang chạy."
}

# --- 2. Đọc đường dẫn thư mục làm việc trước khi xóa chương trình ---
$WorkspaceDir = $DefaultWorkspaceDir
$WorkspaceRecord = Join-Path $ProgramDir "workspace-path.txt"
if (Test-Path $WorkspaceRecord) {
    $Recorded = (Get-Content $WorkspaceRecord -Raw -ErrorAction SilentlyContinue).Trim()
    if ($Recorded) { $WorkspaceDir = $Recorded }
}

# --- 3. Gỡ tự chạy + lối tắt + chương trình/cấu hình/ghép nối ---
Write-Host ""
Write-Host "==> Bước 2/4: Gỡ tự chạy cùng Windows và lối tắt"
foreach ($Shortcut in @(
    (Join-Path ([Environment]::GetFolderPath("Startup")) "Atlas PC.lnk"),
    (Join-Path ([Environment]::GetFolderPath("Desktop")) "Atlas PC.lnk")
)) {
    if (Test-Path $Shortcut) {
        Remove-Item $Shortcut -Force -ErrorAction SilentlyContinue
        if (Test-Path $Shortcut) {
            Write-Host "    [!] Chưa xóa được: $Shortcut — hãy xóa tay file này."
        } else {
            Write-Host "    [OK] Đã xóa: $Shortcut"
            $Removed += $Shortcut
        }
    } else {
        Write-Host "    [OK] Không có: $Shortcut"
    }
}

Write-Host ""
Write-Host "==> Bước 3/4: Xóa chương trình, cấu hình và ghép nối"
if (Test-Path $ProgramDir) {
    Remove-Item $ProgramDir -Recurse -Force -ErrorAction SilentlyContinue
    if (Test-Path $ProgramDir) {
        Write-Host "    [!] Chưa xóa hết được $ProgramDir (có thể file đang bị giữ). Khởi động lại máy rồi xóa tay thư mục này, hoặc chạy lại file gỡ."
    } else {
        Write-Host "    [OK] Đã xóa toàn bộ: $ProgramDir"
        Write-Host "         (gồm chương trình, môi trường Python riêng, cấu hình, ghép nối và quyền đã nhớ)"
        $Removed += $ProgramDir
    }
} else {
    Write-Host "    [OK] Không còn thư mục chương trình: $ProgramDir"
}
# Cấu hình phụ có thể nằm ở AppData\Roaming\AtlasPC (nếu bản agent dùng)
$RoamingDir = Join-Path $env:APPDATA "AtlasPC"
if (Test-Path $RoamingDir) {
    Remove-Item $RoamingDir -Recurse -Force -ErrorAction SilentlyContinue
    if (-not (Test-Path $RoamingDir)) {
        Write-Host "    [OK] Đã xóa cấu hình phụ: $RoamingDir"
        $Removed += $RoamingDir
    } else {
        Write-Host "    [!] Chưa xóa được cấu hình phụ: $RoamingDir — hãy xóa tay thư mục này."
    }
}

# --- 4. Hỏi riêng về thư mục làm việc / file quay màn hình (mặc định giữ) ---
Write-Host ""
Write-Host "==> Bước 4/4: Thư mục làm việc và file quay màn hình"
if (Test-Path $WorkspaceDir) {
    Write-Host "    Thư mục làm việc còn ở: $WorkspaceDir"
    Write-Host "    Trong đó có thể có file Muse đã tạo và file quay màn hình của bạn."
    $DeleteWorkspace = Read-Host "    Xóa luôn thư mục này? Gõ 'xoa' để xóa, nhấn Enter để GIỮ LẠI (mặc định giữ)"
    if ($DeleteWorkspace -eq "xoa") {
        Remove-Item $WorkspaceDir -Recurse -Force -ErrorAction SilentlyContinue
        if (Test-Path $WorkspaceDir) {
            Write-Host "    [!] Chưa xóa hết được $WorkspaceDir — hãy kiểm tra và xóa tay nếu muốn."
            $Kept += $WorkspaceDir
        } else {
            Write-Host "    [OK] Đã xóa thư mục làm việc: $WorkspaceDir"
            $Removed += $WorkspaceDir
        }
    } else {
        Write-Host "    [OK] Đã giữ lại thư mục làm việc: $WorkspaceDir"
        $Kept += $WorkspaceDir
    }
} else {
    Write-Host "    [OK] Không có thư mục làm việc tại: $WorkspaceDir"
}

Write-Host ""
Write-Host "==============================================" -ForegroundColor Green
Write-Host "  GỠ CÀI ĐẶT XONG" -ForegroundColor Green
Write-Host "==============================================" -ForegroundColor Green
Write-Host "Đã xóa:"
if ($Removed.Count -eq 0) { Write-Host "  - (không có gì để xóa)" }
foreach ($Item in $Removed) { Write-Host "  - $Item" }
if ($Kept.Count -gt 0) {
    Write-Host "Đã giữ lại theo lựa chọn của bạn:"
    foreach ($Item in $Kept) { Write-Host "  - $Item" }
}
Write-Host ""
Write-Host "Lưu ý: Tailscale vẫn còn trên máy (không gỡ kèm). Muốn gỡ Tailscale,"
Write-Host "hãy vào Cài đặt Windows > Ứng dụng > Tailscale > Gỡ cài đặt."
Write-Host "Ghép nối với Muse đã bị xóa cùng chương trình; cài lại sau này sẽ ghép nối lại từ đầu."
Read-Host "Nhấn Enter để đóng"
