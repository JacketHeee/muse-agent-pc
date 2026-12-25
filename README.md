# Gói Atlas PC cho người nhận dùng với Muse của họ

## Có gì trong gói
- `Atlas-PC-cho-nguoi-nhan.zip` — gửi cho người anh: agent + bộ cài/gỡ + hướng dẫn cài 1 trang.
- `Atlas-PC-skill-cho-claude.zip` — gửi cho người anh để đưa vào Muse của anh ấy: skill vận hành + helper gọi lệnh + mẫu cấu hình ghép nối.
- Phần phát hành cập nhật (ký bản mới) ở lại phía Atlas, không nằm trong hai file zip trên.

## Điều kiện của người nhận
1. Tài khoản Muse của riêng họ.
2. Tài khoản Tailscale riêng (miễn phí), cài Tailscale trên máy Windows, duyệt cho Muse của họ vào mạng Tailscale của họ.
3. Máy Windows; không cần cài Python trước, bộ cài tự lo.

## Lộ trình cài (khoảng 15 phút, buổi đầu nên ngồi cùng)
1. Người nhận cài Tailscale, đăng nhập tài khoản của họ.
2. Giải nén `Atlas-PC-cho-nguoi-nhan.zip`, chạy `Cai-Atlas-PC.bat`.
3. Đưa `Atlas-PC-skill-cho-claude.zip` vào Muse của họ, nói: "Kết nối với máy tính của tôi".
4. Bấm duyệt cho Muse vào mạng Tailscale của họ khi được hỏi.
5. Bấm nút Ghép nối trên cửa sổ Atlas PC tại máy, đọc mã 8 ký tự cho Muse của họ nhập (mã hạn 10 phút, dùng một lần, không chia sẻ cho ai khác).
6. Muse của họ kiểm tra kết nối, mở thử một ứng dụng, chụp màn hình kiểm chứng.

## An toàn mặc định
- Cài mới khóa, chưa ghép nối thì không nhận lệnh của ai; ghép nối xong chỉ đúng Muse đó ra lệnh được (đúng địa chỉ mạng + khóa riêng).
- Khóa khi khởi động, chủ máy mở theo phiên; Admin tắt; vùng làm việc Đọc + ghi.
- Nút Dừng/Khóa/Ngắt ghép nối chỉ bấm được tại máy; gỡ cài đặt sạch bằng `Go-Atlas-PC.bat`.
- Tự động cập nhật: chỉ nhận bản mới có chữ ký phát hành hợp lệ, máy rảnh mới áp dụng, giữ bản cũ để tự quay lại nếu lỗi, chủ máy tắt được tại máy. Địa chỉ tải bản cập nhật được ghi vào gói sau khi tạo kho phát hành (xem mục còn chờ).

## Kho phát hành cập nhật
- Repo này là kho phát hành: agent tự kiểm tra `release/manifest.json` trên nhánh main, chỉ nhận bản mới có chữ ký phát hành hợp lệ và build lớn hơn bản đang chạy.
- Nghiệm thu cài đặt trên một máy Windows sạch (chưa có Python, có Python sẵn, thiếu Tailscale, khởi động lại, gỡ cài đặt) trước khi gửi người nhận.
