# Hướng dẫn cài Atlas PC Agent (khoảng 15 phút)

Atlas PC giúp Muse của bạn điều khiển máy Windows này (mở ứng dụng, bấm/gõ,
đọc giao diện, làm việc với file) qua mạng riêng Tailscale của chính bạn.
Bạn luôn giữ quyền dừng tại máy.

## Trước khi cài, bạn cần

- Máy Windows và tài khoản Muse của riêng bạn.
- Tài khoản Tailscale của riêng bạn (gói miễn phí là đủ).
- Không cần quyền Admin Windows, không cần cài Python trước.

## Các bước cài

1. **Cài Tailscale:** vào trang chính thức https://tailscale.com/download/windows,
   tải và cài, đăng nhập bằng tài khoản của bạn, đợi trạng thái **Connected**.
2. **Giải nén** gói cài đặt Atlas PC ra một thư mục, rồi chạy **`Cai-Atlas-PC.bat`**.
   Trình cài đặt tự kiểm tra Tailscale, tự chuẩn bị Python (tải bản chính thức
   từ python.org nếu máy chưa có) và thư viện từ PyPI, cài chương trình vào hồ
   sơ người dùng của bạn, tạo lối tắt trên màn hình và bật tự chạy cùng Windows.
   Lỗi ở bước nào, màn hình sẽ báo đúng lỗi đó kèm cách sửa.
3. **Nói với Muse của bạn:** “Kết nối với máy tính của tôi”.
4. **Duyệt kết nối Tailscale** theo hướng dẫn của Muse. Chỉ bạn bấm duyệt được;
   không ai duyệt thay bạn.
5. **Ghép nối:** trên thẻ Atlas PC hiện trên màn hình, bấm nút **Ghép nối** để
   hiện mã, rồi đọc mã đó cho Muse của bạn nhập.
   ⚠️ Mã ghép nối chỉ dùng một lần và là chìa khóa vào máy bạn —
   **không chia sẻ mã cho bất kỳ người nào khác**, kể cả người gửi gói cài này.
6. **Kiểm tra kết nối:** Muse sẽ kiểm tra và mở thử một ứng dụng. Xong là dùng được.

## Quyền kiểm soát luôn ở tay bạn

- **Nút Dừng** trên thẻ Atlas PC: dừng hẳn mọi lệnh từ xa ngay lập tức.
  Chỉ bạn mở lại được tại máy này, Muse không tự mở lại được.
- **Nút Khóa:** khóa không cho ra lệnh; mở khóa tại máy theo phiên bạn chọn.
- **Ngắt ghép nối:** trong thẻ Atlas PC, chọn ngắt ghép nối để xóa quyền của
  Muse đã ghép. Muốn dùng lại thì ghép nối lại từ đầu bằng mã mới.
- Việc dính tiền, gửi tin nhắn thay bạn, mật khẩu, cài phần mềm ngoài:
  Muse phải hỏi bạn trước; mật khẩu/mã xác minh luôn do bạn tự gõ.
- Cập nhật tự động (nếu bạn bật): chỉ áp dụng bản có chữ ký hợp lệ khi máy
  rảnh, không đụng ghép nối/quyền đã cấp, và bạn tắt được tại máy bất cứ lúc nào.

## Gỡ cài đặt

Chạy **`Go-Atlas-PC.bat`** trong gói cài đặt. Trình gỡ sẽ dừng Atlas PC, gỡ tự
chạy cùng Windows, xóa chương trình + cấu hình + ghép nối, và hỏi riêng bạn có
xóa thư mục làm việc/file quay màn hình không (mặc định là giữ lại).
Tailscale không bị gỡ kèm; muốn gỡ thì vào Cài đặt Windows > Ứng dụng.

## Gặp lỗi thường gặp

- **“Chưa có Tailscale” / “Tailscale chưa kết nối”:** cài/đăng nhập Tailscale
  theo bước 1, đợi Connected rồi chạy lại `Cai-Atlas-PC.bat`.
- **Tải Python/thư viện thất bại:** thường do mạng; kiểm tra mạng rồi chạy lại,
  trình cài đặt tiếp tục từ bước dở.
- **Không thấy thẻ Atlas PC:** bấm lối tắt **Atlas PC** trên màn hình; nếu vẫn
  không hiện, chạy lại `Cai-Atlas-PC.bat` và đọc thông báo lỗi trên màn hình.
