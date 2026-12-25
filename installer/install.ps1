# Cài đặt Atlas PC Agent cho người dùng Windows (quyền người dùng thường, không cần Admin).
# Nguồn tải khi thiếu Python: bản Python embeddable chính thức từ python.org.
# Thư viện Python tải từ PyPI (pypi.org) bằng pip.
$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$ProgramDir = Join-Path $env:LOCALAPPDATA "AtlasPC"
$WorkspaceDir = Join-Path $env:USERPROFILE "AtlasPC-Workspace"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PythonEmbedVersion = "3.12.8"
$PythonEmbedUrl = "https://www.python.org/ftp/python/$PythonEmbedVersion/python-$PythonEmbedVersion-embed-amd64.zip"
$GetPipUrl = "https://bootstrap.pypa.io/get-pip.py"
$Packages = @("pyautogui", "pygetwindow", "pyperclip", "pillow", "pywinauto")

function Write-Step($Text) { Write-Host ""; Write-Host "==> $Text" -ForegroundColor Cyan }
function Write-Ok($Text) { Write-Host "    [OK] $Text" -ForegroundColor Green }
function Write-Warn2($Text) { Write-Host "    [!] $Text" -ForegroundColor Yellow }
function Fail($Text) {
    Write-Host ""
    Write-Host "LỖI: $Text" -ForegroundColor Red
    Write-Host "Cài đặt đã dừng lại, chưa hoàn tất. Sửa theo hướng dẫn trên rồi chạy lại Cai-Atlas-PC.bat."
    Read-Host "Nhấn Enter để đóng"
    exit 1
}

Write-Host "=============================================="
Write-Host "  Cài đặt Atlas PC Agent"
Write-Host "  Chương trình sẽ cài vào: $ProgramDir"
Write-Host "  Thư mục làm việc:        $WorkspaceDir"
Write-Host "=============================================="

# --- 1. Tim file agent.py trong goi cai dat ---
Write-Step "Bước 1/6: Tìm file chương trình agent.py"
$AgentSource = $null
foreach ($Candidate in @(
    (Join-Path $ScriptDir "agent.py"),
    (Join-Path (Split-Path -Parent $ScriptDir) "agent\agent.py"),
    (Join-Path $ScriptDir "..\agent\agent.py")
)) {
    if (Test-Path $Candidate) { $AgentSource = (Resolve-Path $Candidate).Path; break }
}
if (-not $AgentSource) {
    Fail "Không tìm thấy agent.py trong gói cài đặt (đã tìm ở thư mục installer và thư mục agent kế bên). Hãy giải nén đầy đủ gói cài đặt rồi chạy lại, đừng chạy file .bat khi còn nằm trong file zip."
}
Write-Ok "Đã tìm thấy: $AgentSource"

# --- 2. Kiem tra Tailscale ---
Write-Step "Bước 2/6: Kiểm tra Tailscale"
$TailscaleExe = $null
$TsCmd = Get-Command tailscale -ErrorAction SilentlyContinue
if ($TsCmd) { $TailscaleExe = $TsCmd.Source }
if (-not $TailscaleExe) {
    foreach ($P in @("$env:ProgramFiles\Tailscale\tailscale.exe", "${env:ProgramFiles(x86)}\Tailscale\tailscale.exe")) {
        if (Test-Path $P) { $TailscaleExe = $P; break }
    }
}
if (-not $TailscaleExe) {
    Write-Warn2 "Máy chưa cài Tailscale. Atlas PC cần Tailscale để Muse của bạn nối tới máy này an toàn."
    Write-Host "    Cách sửa:"
    Write-Host "    1. Mở trang chính thức: https://tailscale.com/download/windows"
    Write-Host "    2. Tải và cài Tailscale, đăng nhập bằng tài khoản của bạn."
    Write-Host "    3. Chạy lại file Cai-Atlas-PC.bat này."
    $Open = Read-Host "    Mở trang tải Tailscale ngay bây giờ? (y/n)"
    if ($Open -eq "y") { Start-Process "https://tailscale.com/download/windows" }
    Fail "Chưa có Tailscale nên chưa thể cài Atlas PC."
}
Write-Ok "Đã có Tailscale: $TailscaleExe"
$TsState = $null
try {
    $TsJson = & $TailscaleExe status --json 2>$null | Out-String
    if ($TsJson) { $TsState = ($TsJson | ConvertFrom-Json).BackendState }
} catch { $TsState = $null }
if ($TsState -ne "Running") {
    Write-Warn2 "Tailscale đã cài nhưng chưa đăng nhập hoặc chưa kết nối (trạng thái: $TsState)."
    Write-Host "    Cách sửa: mở ứng dụng Tailscale ở khay hệ thống (góc dưới bên phải màn hình),"
    Write-Host "    đăng nhập bằng tài khoản của bạn, đợi đến khi trạng thái là Connected,"
    Write-Host "    rồi chạy lại file Cai-Atlas-PC.bat này."
    Fail "Tailscale chưa kết nối."
}
Write-Ok "Tailscale đang kết nối."

# --- 3. Kiểm tra / chuẩn bị Python ---
Write-Step "Bước 3/6: Kiểm tra Python 3.11 trở lên"
function Test-PythonVersion($Exe, $PrefixArgs) {
    try {
        $Out = & $Exe @PrefixArgs -c "import sys; print(str(sys.version_info[0]) + '.' + str(sys.version_info[1]))" 2>$null
        if ($LASTEXITCODE -ne 0 -or -not $Out) { return $false }
        $Parts = "$Out".Trim().Split(".")
        return ([int]$Parts[0] -gt 3) -or ([int]$Parts[0] -eq 3 -and [int]$Parts[1] -ge 11)
    } catch { return $false }
}
$SystemPython = $null; $SystemPythonArgs = @()
$PyLauncher = Get-Command py -ErrorAction SilentlyContinue
if ($PyLauncher -and (Test-PythonVersion $PyLauncher.Source @("-3"))) {
    $SystemPython = $PyLauncher.Source; $SystemPythonArgs = @("-3")
} else {
    $PyCmd = Get-Command python -ErrorAction SilentlyContinue
    if ($PyCmd -and (Test-PythonVersion $PyCmd.Source @())) { $SystemPython = $PyCmd.Source }
}

New-Item -ItemType Directory -Force -Path $ProgramDir | Out-Null
$VenvDir = Join-Path $ProgramDir ".venv"
$EmbedDir = Join-Path $ProgramDir "python-embed"
$AgentPython = $null   # python.exe để cài thư viện
$AgentPythonw = $null  # pythonw.exe để chạy agent không cửa sổ đen

if ($SystemPython) {
    Write-Ok "Đã có Python trên máy: $SystemPython"
    if (-not (Test-Path (Join-Path $VenvDir "Scripts\python.exe"))) {
        Write-Host "    Đang tạo môi trường ảo riêng cho Atlas PC..."
        & $SystemPython @SystemPythonArgs -m venv $VenvDir
        if ($LASTEXITCODE -ne 0) { Fail "Tạo môi trường ảo Python thất bại. Hãy cài lại Python từ python.org (bản 3.11 trở lên, tích chọn 'Add python.exe to PATH') rồi chạy lại." }
    }
    $AgentPython = Join-Path $VenvDir "Scripts\python.exe"
    $AgentPythonw = Join-Path $VenvDir "Scripts\pythonw.exe"
} else {
    Write-Warn2 "Máy chưa có Python 3.11 trở lên. Sẽ tải bản Python $PythonEmbedVersion embeddable chính thức từ python.org:"
    Write-Host "    $PythonEmbedUrl"
    $EmbedPython = Join-Path $EmbedDir "python.exe"
    if (-not (Test-Path $EmbedPython)) {
        $ZipPath = Join-Path $env:TEMP "python-$PythonEmbedVersion-embed-amd64.zip"
        try {
            Invoke-WebRequest -Uri $PythonEmbedUrl -OutFile $ZipPath -UseBasicParsing
        } catch {
            Fail "Tải Python từ python.org thất bại ($($_.Exception.Message)). Kiểm tra mạng rồi chạy lại, hoặc tự cài Python 3.11 trở lên từ https://www.python.org/downloads/ rồi chạy lại file này."
        }
        New-Item -ItemType Directory -Force -Path $EmbedDir | Out-Null
        Expand-Archive -Path $ZipPath -DestinationPath $EmbedDir -Force
        Remove-Item $ZipPath -Force -ErrorAction SilentlyContinue
    }
    if (-not (Test-Path $EmbedPython)) { Fail "Giải nén Python embeddable thất bại, không thấy $EmbedPython. Hãy xóa thư mục $EmbedDir rồi chạy lại." }
    # Bật site-packages cho bản embeddable (bỏ dấu # trước 'import site' trong file ._pth)
    $PthFile = Get-ChildItem -Path $EmbedDir -Filter "python*._pth" | Select-Object -First 1
    if ($PthFile) {
        $PthText = Get-Content $PthFile.FullName -Raw
        $PthText = $PthText -replace "#\s*import site", "import site"
        if ($PthText -notmatch "Lib\\site-packages") { $PthText = $PthText.TrimEnd() + "`r`nLib\site-packages`r`n" }
        Set-Content -Path $PthFile.FullName -Value $PthText -Encoding ASCII
    }
    $AgentPython = $EmbedPython
    $AgentPythonw = Join-Path $EmbedDir "pythonw.exe"
    Write-Ok "Đã chuẩn bị Python riêng trong thư mục chương trình."
}

# --- 4. Cai thu vien tu PyPI ---
Write-Step "Bước 4/6: Cài thư viện cần thiết từ PyPI (pypi.org)"
& $AgentPython -m pip --version *> $null
if ($LASTEXITCODE -ne 0) {
    Write-Host "    Chưa có pip, đang tải get-pip.py từ bootstrap.pypa.io..."
    $GetPipPath = Join-Path $env:TEMP "get-pip.py"
    try { Invoke-WebRequest -Uri $GetPipUrl -OutFile $GetPipPath -UseBasicParsing }
    catch { Fail "Tải get-pip.py thất bại ($($_.Exception.Message)). Kiểm tra mạng rồi chạy lại." }
    & $AgentPython $GetPipPath --no-warn-script-location
    if ($LASTEXITCODE -ne 0) { Fail "Cài pip thất bại. Kiểm tra mạng rồi chạy lại file Cai-Atlas-PC.bat." }
    Remove-Item $GetPipPath -Force -ErrorAction SilentlyContinue
}
Write-Host "    Thư viện: $($Packages -join ', ')"
& $AgentPython -m pip install --upgrade --no-warn-script-location @Packages
if ($LASTEXITCODE -ne 0) {
    Fail "Cài thư viện từ PyPI thất bại. Thường do mạng chậm/mất mạng hoặc bị chặn. Kiểm tra mạng rồi chạy lại; script sẽ tiếp tục từ bước này."
}
Write-Ok "Đã cài xong thư viện."

# --- 5. Chep chuong trinh, tao loi tat + tu chay cung Windows ---
Write-Step "Bước 5/6: Chép chương trình và tạo lối tắt"
Copy-Item -Path $AgentSource -Destination (Join-Path $ProgramDir "agent.py") -Force
New-Item -ItemType Directory -Force -Path $WorkspaceDir | Out-Null
# Ghi lại đường dẫn thư mục làm việc để gỡ cài đặt biết mà hỏi xóa
Set-Content -Path (Join-Path $ProgramDir "workspace-path.txt") -Value $WorkspaceDir -Encoding UTF8
Write-Ok "Đã chép agent.py vào $ProgramDir"
Write-Ok "Thư mục làm việc: $WorkspaceDir"

$Shell = New-Object -ComObject WScript.Shell
function New-Shortcut($Path, $Target, $Arguments, $WorkDir, $Description) {
    $Sc = $Shell.CreateShortcut($Path)
    $Sc.TargetPath = $Target
    $Sc.Arguments = $Arguments
    $Sc.WorkingDirectory = $WorkDir
    $Sc.Description = $Description
    $Sc.Save()
}
$AgentArgs = '"' + (Join-Path $ProgramDir "agent.py") + '"'
$DesktopShortcut = Join-Path ([Environment]::GetFolderPath("Desktop")) "Atlas PC.lnk"
New-Shortcut $DesktopShortcut $AgentPythonw $AgentArgs $ProgramDir "Chạy Atlas PC Agent"
Write-Ok "Đã tạo lối tắt 'Atlas PC' trên màn hình."
$StartupDir = [Environment]::GetFolderPath("Startup")
$StartupShortcut = Join-Path $StartupDir "Atlas PC.lnk"
New-Shortcut $StartupShortcut $AgentPythonw $AgentArgs $ProgramDir "Tự chạy Atlas PC Agent cùng Windows"
Write-Ok "Đã bật tự chạy cùng Windows (thư mục Startup của riêng bạn)."

# --- 6. Chay agent lan dau + huong dan ghep noi ---
Write-Step "Bước 6/6: Chạy Atlas PC lần đầu"
$AlreadyRunning = $false
try {
    $Procs = Get-CimInstance Win32_Process -Filter "Name='pythonw.exe' OR Name='python.exe'" -ErrorAction SilentlyContinue
    foreach ($Proc in $Procs) {
        if ($Proc.CommandLine -and $Proc.CommandLine -like "*$ProgramDir*agent.py*") { $AlreadyRunning = $true }
    }
} catch { }
if ($AlreadyRunning) {
    Write-Ok "Atlas PC đã đang chạy sẵn, không chạy thêm bản nữa."
} else {
    Start-Process -FilePath $AgentPythonw -ArgumentList $AgentArgs -WorkingDirectory $ProgramDir
    Start-Sleep -Seconds 3
    Write-Ok "Đã khởi động Atlas PC. Thẻ trạng thái Atlas PC sẽ hiện trên màn hình."
}

Write-Host ""
Write-Host "==============================================" -ForegroundColor Green
Write-Host "  CÀI ĐẶT XONG. Bước tiếp theo: GHÉP NỐI" -ForegroundColor Green
Write-Host "==============================================" -ForegroundColor Green
Write-Host "1. Mở Muse của bạn và nói: 'Kết nối với máy tính của tôi'."
Write-Host "2. Muse sẽ hướng dẫn bạn duyệt kết nối Tailscale (chỉ bạn bấm duyệt được)."
Write-Host "3. Trên thẻ Atlas PC trên màn hình này, bấm nút 'Ghép nối' để hiện mã ghép nối."
Write-Host "4. Đọc mã đó cho Muse của bạn nhập. Mã chỉ dùng một lần, KHÔNG chia sẻ cho người khác."
Write-Host "5. Muse kiểm tra kết nối xong là dùng được. Nút Dừng/Khóa trên thẻ Atlas PC"
Write-Host "   luôn thắng mọi lệnh từ xa; chỉ bạn mở lại được tại máy này."
Write-Host ""
Write-Host "Gỡ cài đặt sau này: chạy file Go-Atlas-PC.bat trong gói cài đặt."
Read-Host "Nhấn Enter để đóng"
