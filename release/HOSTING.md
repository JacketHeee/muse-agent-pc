# Nơi đặt file cập nhật Atlas PC — so sánh và khuyến nghị

Nhu cầu: agent trên máy người nhận tự tải `manifest.json` + file
`atlas-pc-agent-<version>.py` định kỳ, không đăng nhập, URL ổn định lâu dài,
không tốn tiền. Mọi bản đều có chữ ký RSA kiểm bằng khóa công khai nhúng
trong agent, nên nơi chứa file **không cần được tin tưởng về nội dung** —
chỉ cần còn sống và tải được.

## So sánh

| Tiêu chí | GitHub Releases (repo công khai) | Cloudflare Pages / R2 | Muse storage |
|---|---|---|---|
| URL ổn định | Có: `github.com/<chủ>/<repo>/releases/download/<tag>/<file>`; thêm đường `releases/latest/download/manifest.json` luôn trỏ bản mới nhất | Pages: `<dự án>.pages.dev/<file>` ổn định; R2: cần tên miền riêng hoặc URL `r2.dev` (Cloudflare khuyến cáo không dùng cho production) | Không: link có hạn dùng, hết hạn là máy người nhận không tải được nữa |
| Tải không cần đăng nhập | Có, với repo công khai | Có | Có, nhưng chỉ tới khi link hết hạn |
| Chi phí / điều kiện | Miễn phí; cần tài khoản GitHub (Đại ca đã có) | Pages miễn phí; R2 có hạn mức miễn phí nhưng thường đòi gắn phương thức thanh toán khi mở | Miễn phí trong hạn mức Muse |
| Giới hạn file | Asset tối đa 2 GB/file — thừa cho agent ~0,8 MB | Pages: file tĩnh tối đa 25 MB — đủ; R2 thừa | Theo hạn mức lưu trữ |
| Nếu nơi chứa bị chiếm | Kẻ tấn công thay được manifest/file, nhưng chữ ký sai → agent từ chối áp dụng. Rủi ro còn lại: làm ngừng cập nhật (xóa file) hoặc trỏ về bản cũ đã ký hợp lệ — chặn bằng luật agent chỉ nhận `build` lớn hơn bản đang chạy | Như GitHub: chữ ký chống giả mạo, còn rủi ro ngừng cập nhật / quay bản cũ | Như trên, cộng thêm link hết hạn tự nhiên |
| Vận hành | Atlas tạo release mới mỗi bản; lịch sử bản cũ giữ nguyên, quay lại dễ | Phải đẩy file lên mỗi bản; Pages hợp trang tĩnh hơn là kho phát hành có phiên bản | Phải tải lại + đổi link mỗi lần hết hạn, agent không tự biết link mới |

## Khuyến nghị: GitHub Releases, một repo công khai riêng chỉ chứa bản phát hành

Lý do: URL `latest` ổn định để agent tự kiểm tra bản mới mà không cần biết
trước phiên bản; tải không đăng nhập; miễn phí; lịch sử từng bản rõ ràng;
chữ ký đã lo phần chống giả mạo nên repo công khai không lộ gì nhạy cảm —
repo chỉ chứa `manifest.json` + file agent đã đóng gói, không chứa khóa bí
mật, không chứa dữ liệu máy Đại ca.

Luồng cập nhật: agent tải `https://github.com/<chủ>/<repo>/releases/latest/download/manifest.json`
→ kiểm chữ ký bằng khóa công khai → nếu `build` lớn hơn bản đang chạy thì
tải file theo `url` trong manifest → đối chiếu `sha256` → áp dụng khi máy
rảnh, giữ bản cũ để rollback.

## Đại ca cần làm một lần

1. Tạo một repo GitHub **công khai** riêng cho phát hành (ví dụ
   `atlas-pc-releases`), không dùng repo chứa mã nguồn/dữ liệu riêng.
2. Bật xác thực hai lớp (2FA) cho tài khoản GitHub nếu chưa bật — tài khoản
   này là nơi duy nhất đăng được bản mới.
3. Báo em tên repo (`<chủ>/<repo>`); từ đó em tự tạo release mỗi bản mới
   (vẫn xin thẻ duyệt khi đẩy lên như quy tắc hiện tại), và ghi URL manifest
   vào gói cài cho người nhận.

Chưa tạo repo/tài khoản nào trong bước này; chờ Đại ca chốt tên repo.
