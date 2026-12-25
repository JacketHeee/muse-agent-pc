# Atlas PC — phát hành có chữ ký (tự động cập nhật)

- `release-public-key.pem` — khóa công khai RSA, nhúng vào agent đóng gói để
  kiểm chữ ký bản cập nhật. Khóa bí mật nằm ngoài thư mục này, không bao giờ
  chép vào gói cài/manifest/repo phát hành.
- `make_release.py` — phía Atlas: tính sha256, ký chuỗi
  `version|build|sha256` (RSA-PKCS1v15-SHA256 qua openssl, khóa lấy từ biến
  môi trường `ATLAS_RELEASE_KEY`), xuất `manifest.json`
  (version/build/url/sha256/signature base64) + file
  `atlas-pc-agent-<version>.py`.
- `verify_manifest.py` — kiểm độc lập thuần Python thư viện chuẩn: phân tích
  modulus/exponent từ PEM, kiểm chữ ký bằng `pow()`, tùy chọn đối chiếu
  sha256 file agent. Mã thoát 0 = ĐẠT, 1 = RỚT.
- `HOSTING.md` — so sánh nơi đặt file cập nhật; khuyến nghị GitHub Releases
  repo công khai riêng.

## Kết quả test (26/12/2026, agent giả lập, 2 vòng)

Vòng 1 — bản giả 0.87.0/build 87:
- `make_release.py` tạo manifest + file: ĐẠT.
- `verify_manifest.py` (manifest + file): ĐẠT, mã thoát 0.
- Thêm 1 byte vào file agent rồi kiểm: RỚT đúng (sha256 khác manifest), mã thoát 1.
- Sửa `build` 87→88 trong manifest rồi kiểm: RỚT đúng (chữ ký không khớp), mã thoát 1.

Vòng 2 — bản giả 0.88.0/build 88:
- Phát hành + kiểm manifest kèm file: ĐẠT, mã thoát 0.
- Đổi `sha256` trong manifest thành toàn số 0: RỚT đúng (chữ ký không khớp), mã thoát 1.
- Trộn manifest vòng 1 với file vòng 2: RỚT đúng (sha256 khác), mã thoát 1.
- Manifest chỉ có đúng 5 trường version/build/url/sha256/signature, không chứa khóa.

Sản phẩm test nằm ở `test-output/` (agent giả lập, không phải bản thật).
