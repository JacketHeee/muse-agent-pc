# Bộ cài đặt Atlas PC Agent — ghi chú kiểm chứng

## File trong thư mục này

| File | Vai trò |
|---|---|
| `Cai-Atlas-PC.bat` | Điểm chạy cài đặt (bấm đúp), gọi `install.ps1` |
| `install.ps1` | Cài đặt: kiểm tra Tailscale + Python, chuẩn bị Python embeddable chính thức từ python.org nếu thiếu, cài thư viện từ PyPI, chép `agent.py`, lối tắt màn hình + tự chạy cùng Windows (Startup), chạy lần đầu, hướng dẫn ghép nối |
| `Go-Atlas-PC.bat` | Điểm chạy gỡ cài đặt (bấm đúp), gọi `uninstall.ps1` |
| `uninstall.ps1` | Dừng agent, gỡ tự chạy/lối tắt, xóa chương trình + cấu hình + ghép nối, hỏi riêng xóa thư mục làm việc/file quay màn hình (mặc định giữ), báo rõ đã xóa/giữ gì |
| `HUONG-DAN-CAI.md` | Hướng dẫn 1 trang tiếng Việt cho người nhận |
| `README.md` | File này: kết quả kiểm chứng và giả định |

## Quy ước vị trí (để các phần khác của gói khớp nhau)

- Chương trình cài vào `%LOCALAPPDATA%\AtlasPC` (hồ sơ người dùng, không cần Admin Windows).
- Thư mục làm việc mặc định `%USERPROFILE%\AtlasPC-Workspace`; installer ghi đường dẫn vào
  `%LOCALAPPDATA%\AtlasPC\workspace-path.txt` để uninstaller hỏi xóa đúng thư mục.
- Installer tìm `agent.py` theo thứ tự: cùng thư mục installer → `..\agent\agent.py`.
- Tự chạy cùng Windows bằng lối tắt trong thư mục Startup của người dùng, trỏ tới
  `pythonw.exe` (môi trường ảo `.venv` nếu máy có Python 3.11+, hoặc `python-embed` nếu tải bản embeddable).
- Nếu máy thiếu Python: tải `python-3.12.8-embed-amd64.zip` từ `https://www.python.org/ftp/python/3.12.8/`
  (nguồn chính thức python.org, nêu rõ trong script), bật `import site` trong file `._pth`,
  cài pip bằng `get-pip.py` từ `https://bootstrap.pypa.io/get-pip.py`, rồi cài
  `pyautogui pygetwindow pyperclip pillow pywinauto` từ PyPI.
- Tailscale không tự cài: thiếu/chưa đăng nhập thì báo tiếng Việt, hướng dẫn cài từ
  https://tailscale.com/download/windows và dừng cài đặt (không im lặng thất bại).
- Mọi thông báo tiếng Việt có dấu; hai file `.ps1` lưu UTF-8 kèm BOM để Windows PowerShell 5.1 đọc đúng dấu.
  Hai file `.bat` để ASCII không dấu + `chcp 65001` để tránh lỗi mã hóa khi bấm đúp.

## Giả định về agent đóng gói (phần agent làm song song cần khớp)

- Agent chạy bằng `pythonw.exe agent.py` trong thư mục chương trình và tự hiện thẻ trạng thái.
- Thẻ có nút **Ghép nối** hiện mã một lần, nút **Dừng**, **Khóa**, **Ngắt ghép nối** như hướng dẫn đã viết.
- Cấu hình/ghép nối/quyền đã nhớ nằm trong thư mục chương trình (uninstaller xóa cả thư mục;
  đồng thời xóa `%APPDATA%\AtlasPC` nếu tồn tại).

## Đã kiểm chứng (26/12/2026, trên máy Atlas — Linux)

- Máy này **không có** `pwsh`/`powershell` nên **chưa kiểm cú pháp bằng PowerShell thật,
  chưa chạy thử trên Windows**. Đã rà soát tĩnh:
  - Cân bằng ngoặc `{}` `()` `[]` sau khi loại chuỗi/chú thích: install.ps1 46/46, 64/64, 10/10;
    uninstall.ps1 31/31, 32/32, 4/4 — đều khớp.
  - Không dòng nào có số dấu ngoặc kép lẻ trong cả hai script.
  - Đọc lại toàn bộ logic: đường lỗi đều báo tiếng Việt + cách sửa rồi dừng (install)
    hoặc báo phần chưa xóa được (uninstall), không nuốt lỗi im lặng.
- Grep chuỗi riêng: không có IP Tailscale của bất kỳ máy nào, không tên/email riêng,
  không đường dẫn ổ D gắn cứng, không cổng gắn cứng trong toàn bộ thư mục installer.
- Kiểm tra lại lần hai bằng grep độc lập sau khi viết README (kết quả ghi trong báo cáo bàn giao).

## Chưa kiểm thật trên Windows (cần một máy Windows sạch để nghiệm thu)

1. Chạy `Cai-Atlas-PC.bat` trên máy chưa có Python: tải embeddable + get-pip + cài 5 thư viện từ PyPI.
2. Chạy trên máy đã có Python 3.11+: tạo `.venv` và cài thư viện.
3. Máy chưa cài/chưa đăng nhập Tailscale: thông báo + mở trang tải.
4. Lối tắt màn hình/Startup mở đúng agent không cửa sổ đen; khởi động lại Windows agent tự chạy.
5. `Go-Atlas-PC.bat`: dừng agent đang chạy, xóa sạch chương trình/cấu hình/ghép nối,
   hỏi xóa thư mục làm việc đúng mặc định giữ.
