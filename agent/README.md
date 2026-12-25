# Atlas PC Agent — bản đóng gói cho người dùng khác

Dựa trên Atlas PC Agent 0.86.0 (`pc-control/agent.py`), giữ nguyên lõi điều khiển và các chốt an toàn cũ: chỉ nghe trên IP Tailscale cổng 8765, nút Dừng/Khóa chỉ gỡ tại máy, chặn file bí mật/app ngân hàng/mật khẩu, hộp phê duyệt tại máy, sao lưu + rollback khi cập nhật.

## Đã đổi so với bản gốc

1. **Bỏ allowlist IP gắn cứng.** Không còn `DEFAULT_ALLOWED`/IP Muse của chủ cũ/`allowed.txt`. Cài mới chưa ghép nối thì khóa, không nhận lệnh điều khiển nào; `GET /ping` không token chỉ trả `{ok, paired, locked, version, build}`.
2. **Ghép nối bằng mã một lần.** Chủ máy bấm **Ghép nối** trên cửa sổ Atlas PC → mã 8 ký tự hiện tại máy, hạn 10 phút, dùng 1 lần, tối đa 5 lần thử sai (chỉ lưu hash mã). Muse của chủ máy gọi `POST /pair {"code": "..."}` từ IP Tailscale (100.64.0.0/10) → nhận token riêng đúng 1 lần; máy chỉ lưu hash token + IP vào `pairing.json` cạnh agent. Mọi lệnh sau đó bắt buộc đúng IP đã ghép **và** header `X-Atlas-Token` (hoặc `Authorization: Bearer ...`) khớp hash, so sánh constant-time; sai → 401. Ghép lại sẽ thay token cũ.
3. **Mặc định an toàn khi cài mới:** khóa khi khởi động, mở theo phiên 1 giờ tại máy (nút Mở khóa/hộp thoại xin quyền); Admin tắt; chế độ vùng riêng mặc định **Đọc + ghi**; tự động cập nhật **bật** nhưng chỉ nhận bản có chữ ký hợp lệ, chủ máy tắt được tại máy.
4. **Thư mục nhà linh hoạt:** có ổ D thì `D:\Atlas`, không thì `Atlas` trong hồ sơ người dùng (kèm bản `-Workspace` dự phòng như cũ). Gốc tạo thư mục mới không hỏi cũng theo đó. Bỏ chữ "Đại ca" khỏi giao diện/thông báo, dùng "bạn/chủ máy".
5. **Tự động cập nhật có chữ ký.** Luồng nền kiểm tra mỗi 6 giờ (cấu hình `update_config.json` cạnh agent: `{"manifest_url": "...", "interval_s": 21600}`, hoặc biến môi trường `ATLAS_UPDATE_MANIFEST_URL`; URL trống = không gọi mạng). Manifest JSON: `version`, `build`, `url`, `sha256`, `signature` — chữ ký RSA-PKCS1v15-SHA256 (base64) trên chuỗi `version|build|sha256`, kiểm bằng khóa công khai RSA 3072 nhúng trong agent (modulus/exponent lấy từ `../release/release-public-key.pem`, kiểm bằng `pow()` thuần, không thư viện ngoài). Chỉ áp dụng khi chữ ký đúng, build mới hơn, máy rảnh (không task/lệnh đang chạy, không Dừng), file tải qua https, sha256 khớp, biên dịch được; sao lưu bản cũ + rollback như cơ chế cũ; không đụng `pairing.json`/quyền/cấu hình. `POST /update` từ xa cũng bắt buộc header `X-SHA256`, `X-Signature`, `X-Version`, `X-Build` hợp lệ — không còn đường cập nhật không chữ ký. Nếu chủ máy tắt tự động cập nhật, luồng nền không kiểm tra; `POST /update` có chữ ký vẫn hỏi tại máy như cũ.
6. **Ngắt ghép nối tại máy:** nút **Ngắt ghép nối** trên cửa sổ Atlas PC xóa token/IP đã ghép + quyền đã nhớ (`permissions.json`), khóa lại, chế độ về Đọc + ghi, Admin tắt — quay về trạng thái chưa ghép nối.

## Kiểm chứng (Linux, mock phần Windows)

- `test_package_agent.py`: **45 PASS, 0 FAIL**, chạy 3 vòng cho cùng kết quả. Test tự sinh cặp khóa RSA riêng trong thư mục tạm (không dùng khóa thật), copy agent sang thư mục tạm để không đụng trạng thái thật. Bao phủ: không còn IP mặc định/chữ "Đại ca", khóa nhúng 3072 bit, mặc định an toàn, ghép nối đúng/sai/hết hạn/giới hạn thử/IP lạ, token+IP hai chiều, file ghép nối chỉ chứa hash, mở khóa theo phiên, chữ ký đúng/sai/lệch version/lệch sha, `apply_update` chặn bản không chữ ký, manifest đúng/sai/cũ/tắt tự cập nhật/chưa cấu hình, HTTP thật cho ping tối thiểu + 401, ngắt ghép nối sạch.
- `py_compile -W error::SyntaxWarning` sạch cho cả `agent.py` và file test.
- Kiểm chéo độc lập: modulus/exponent nhúng trong agent khớp đúng `release-public-key.pem`.

## Chưa kiểm được trên Windows thật

- Nút Ghép nối/Ngắt ghép nối trên cửa sổ Atlas PC (hiển thị mã, bố cục) — mới kiểm logic, chưa nhìn giao diện thật.
- Ghép nối đầu-cuối qua Tailscale thật giữa hai máy, và Muse phía người nhận gửi header token.
- Cập nhật thật bằng manifest ký bằng khóa phát hành thật + script canh/rollback trên Windows; hiện mới kiểm bằng khóa test và manifest giả lập.
- Thư mục nhà trên máy không có ổ D, tự chạy cùng Windows, đóng gói installer — thuộc phần installer, chưa làm ở thư mục này.
