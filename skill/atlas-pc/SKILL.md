---
name: atlas-pc
description: Kết nối, ghép nối và vận hành an toàn Atlas PC Agent trên máy Windows của chủ máy qua Tailscale của chính chủ máy. Dùng khi chủ máy yêu cầu điều khiển ứng dụng Windows, kiểm tra kết nối máy tính, hoặc cài đặt/ghép nối Atlas PC lần đầu.
---

# Atlas PC — điều khiển máy Windows của chủ máy

Atlas PC Agent là chương trình chạy trên máy Windows của chủ máy. Nó nhận lệnh
từ Muse của chủ máy qua mạng Tailscale **của chính chủ máy** và thực thi bằng
chuột/phím ảo, cây giao diện (UIA) và các lệnh có chốt an toàn tại máy.
Chủ máy luôn giữ quyền dừng tại máy; nút Dừng thắng mọi lệnh từ xa.

File đi kèm skill này:

- `pc.py` — helper gọi lệnh (ping, pair, post, get). Mọi lệnh đi qua helper này.
- `atlas-pc.example.json` — mẫu cấu hình. Bản thật là `atlas-pc.json` cạnh
  `pc.py`, chứa địa chỉ máy đích và token ghép nối. **Không chia sẻ, không in,
  không đưa file cấu hình thật vào chat, log hay kho mã.**
- `app-memory/INDEX.md` — mục lục bộ nhớ ứng dụng của máy chủ máy, Muse tự ghi
  dần khi dùng (xem mục Bộ nhớ ứng dụng).

## Điều kiện tiên quyết

1. Chủ máy có tài khoản Muse của riêng họ.
2. Chủ máy có tài khoản Tailscale của riêng họ, đã cài Tailscale trên máy
   Windows đích và đăng nhập.
3. Muse được chủ máy duyệt vào tailnet của chủ máy (kết nối Tailscale của
   Muse in ra một liên kết duyệt; chỉ chủ tài khoản bấm duyệt được). Không
   dùng chung tailnet của người khác: ai ở trong tailnet cũng nhìn thấy máy.
4. Atlas PC Agent đã được cài trên máy Windows đích và đang chạy. Agent chỉ
   nghe trên địa chỉ Tailscale của máy (cổng mặc định 8765), không mở ra
   Internet hay mạng LAN.

Thiếu điều kiện nào thì hướng dẫn chủ máy bổ sung điều kiện đó trước, từng
bước một, và chờ chủ máy xác nhận xong mới đi tiếp. Mật khẩu, mã xác thực hai
lớp và mã ghép nối do chủ máy tự đọc/tự gõ; Muse không xin mật khẩu qua chat.

## Kết nối lần đầu (ghép nối)

Chỉ ghép nối khi chưa có `atlas-pc.json` hợp lệ hoặc token đã bị thu hồi tại
máy. Agent mới cài ở trạng thái khóa: chưa ghép nối thì không nhận lệnh điều
khiển của bất kỳ ai.

1. Hỏi chủ máy địa chỉ Tailscale của máy Windows đích (dạng `100.x.y.z`, xem
   trong ứng dụng Tailscale trên máy đó) và tên gọi của máy để ghi cấu hình.
2. Hướng dẫn chủ máy mở Atlas PC Agent tại máy, bấm **Ghép nối**. Agent hiện
   một mã ngắn hạn dùng một lần tại máy.
3. Chủ máy đọc mã cho Muse. Gọi ghép nối ngay khi mã còn hạn:

   ```bash
   python3 pc.py pair <mã-ghép-nối> <địa-chỉ-tailscale-của-máy>
   ```

   Lệnh này gọi `POST /pair` với mã một lần; agent trả token riêng cho Muse
   này. Helper tự lưu token vào `atlas-pc.json` cạnh `pc.py` với quyền file
   hạn chế (chỉ chủ sở hữu đọc/ghi được). **Không in token ra màn hình, không
   lặp lại token trong chat, không ghi token vào nhật ký hay bộ nhớ.**
4. Kiểm tra ngay sau ghép nối: `python3 pc.py ping`. Ping phải trả đúng tên
   máy, phiên bản agent và trạng thái không Dừng/không Khóa. Nếu ping trả
   `pairing_required` hoặc lỗi xác thực, dừng lại và báo chủ máy; không đoán
   token, không thử mã khác.
5. Thử một lệnh chỉ đọc vô hại (ví dụ liệt kê cửa sổ đang mở) rồi báo kết quả
   thật cho chủ máy. Chỉ khi bước này đạt mới coi là kết nối xong.

Mã ghép nối sai hoặc hết hạn: nhờ chủ máy bấm Ghép nối lại để lấy mã mới.
Không thử mã nhiều lần liên tiếp; agent giới hạn số lần thử và khóa tạm thời
khi thử sai quá nhiều.

Thu hồi ghép nối do chủ máy làm tại máy (nút Ngắt ghép nối). Khi token bị thu
hồi, mọi lệnh sẽ bị từ chối; Muse báo rõ và chỉ ghép nối lại khi chủ máy
yêu cầu.

## Vận hành

### Trước mọi việc: ping

Luôn `ping` trước khi gửi lệnh điều khiển. Ping cho biết máy có trực tuyến
không, agent phiên bản nào, có đang Dừng/Khóa không, chủ máy có đang dùng
chuột/phím không. Máy không trả lời ping thì báo chủ máy kiểm tra máy có bật,
Tailscale có đang chạy và agent có đang mở không; không gửi lệnh mù.

### Chọn đúng công cụ

- Việc trên web: dùng tiện ích Muse trong Chrome của chủ máy nếu có. Không
  dùng Atlas PC để bấm chuột trong trang web.
- Việc trong ứng dụng Windows đã cài (trình duyệt ngoài trang web, ứng dụng
  nhắn tin, trình quản lý file, phần mềm chuyên dụng…): dùng Atlas PC.
- Hộp thoại hệ thống mà tiện ích Chrome không bấm được (hộp chọn file của
  Windows, khung chọn tài khoản của Chrome) thì dùng Atlas PC bấm tiếp.

### Chuột/phím ảo là mặc định

- Ưu tiên đọc cây giao diện (UIA) và bấm đúng nút theo tên/định danh mà không
  di con trỏ thật, không giành tiêu điểm của chủ máy.
- Khi ứng dụng không lộ nút qua UIA mới dùng chuột/phím ảo gửi thẳng vào cửa
  sổ. Chuột thật chỉ dùng khi chủ máy cho phép riêng cho việc đó và nhìn theo
  được; ứng dụng không nhận chuột ảo thì báo rõ, không tự giành chuột thật.
- Chủ máy đang tự dùng chuột/phím thì việc cần chuột/phím thật phải chờ.
  Helper đã xử lý trạng thái bận (`main_busy`/`waiting_user`) bằng cách thử
  lại có nghỉ; không tự gửi chồng lệnh.
- Gộp các bước liên quan vào một lệnh/lô và chụp một ảnh để kiểm kết quả thay
  vì chụp từng bước. Chờ tiêu đề cửa sổ đổi thay vì ngủ cố định; chờ quá hạn
  thì dừng lô, không chạy tiếp bước sau.

### Gõ chữ và gửi

- Bấm vào ô nhập trước, chờ khoảng 0,6 giây, rồi mới gõ. Lần gõ đầu ngay sau
  khi đổi cửa sổ hay bị hụt; ô nhập có thể còn chữ cũ.
- Chụp kiểm tra đúng chữ trong ô trước khi bấm Enter/gửi. Chỉ báo "đã gửi"
  khi ảnh chụp cho thấy tin đã xuất hiện trong cuộc trò chuyện.
- Tiếng Việt bị rớt dấu khi gõ trực tiếp thì dùng dán qua clipboard.

### Nút Dừng là dừng hẳn

Chủ máy bấm Dừng tại máy (nút trên thẻ agent hoặc phím tắt) thì mọi lệnh bị
từ chối với lỗi `stopped`. Helper ném ngoại lệ `PCStopped` và chặn mọi lệnh
tiếp theo trong cùng tiến trình. **Không thử lại, không tìm đường vòng.**
Chỉ tiếp tục khi chủ máy nói rõ đã bấm Tiếp tục tại máy. Khóa cũng vậy: chỉ
mở khóa tại máy, Muse không tự mở được.

Phản hồi rỗng hoặc hết giờ chờ (`no_response`, `main_timeout` đang chạy)
không có nghĩa lệnh chưa chạy. Không gửi lại lệnh có tác dụng; hãy ping rồi
kiểm kết quả thật (chụp màn hình, hỏi kết quả theo mã lệnh) trước khi quyết
định.

### Hỏi chủ máy trước

Luôn hỏi và chờ đồng ý rõ ràng trước các việc: dính tiền/thanh toán, gửi tin
nhắn thay chủ máy (khi chủ máy chưa nêu rõ người nhận và nội dung), mật khẩu
và mã xác thực (chủ máy tự gõ), cài phần mềm mới (nêu tên và nguồn chính thức
trước), xóa/ghi đè/di chuyển dữ liệu ngoài vùng làm việc riêng của agent,
đăng/đưa nội dung lên công khai. Quyền đã cấp cho một việc không tự mở rộng
sang việc khác.

Vùng làm việc riêng của agent trên máy (thư mục chọn lúc cài) là nơi làm việc
thoải mái. Ngoài vùng đó, mặc định chỉ đọc khi chủ máy đã bật quyền tương ứng
tại máy; ghi/xóa ngoài vùng bị agent từ chối hoặc hỏi tại máy. Từ xa chỉ hạ
được mức quyền, không nâng được.

### Chặn cứng — không tìm cách lách

Agent tự chặn, và Muse không được tìm đường vòng, với:

- Ứng dụng ngân hàng, ví điện tử, thanh toán, xác thực hai lớp, quản lý mật
  khẩu, tin nhắn SMS, màn hình khóa bảo mật, ô mật khẩu và nút dính tiền.
- File bí mật ở mọi chế độ, kể cả trong vùng làm việc riêng: `.env*`, khóa
  riêng, chứng chỉ, thư mục `.ssh`/`.aws`/`.gnupg`, dữ liệu đăng nhập trình
  duyệt (mật khẩu, cookie), ví tiền mã hóa, thông tin đăng nhập Windows.
- Màn hình cấp quyền/cài đặt hệ thống và chính cửa sổ cấu hình của agent.

Gặp các màn hình trên thì dừng thao tác đó, báo chủ máy tự làm bước đó tại
máy.

## Cập nhật tự động có chữ ký

Agent tự kiểm tra bản mới định kỳ và tự áp dụng khi máy rảnh, không đang làm
việc dở và không ở trạng thái Dừng. Mỗi bản cập nhật mang chữ ký số của khóa
phát hành; agent kiểm chữ ký trước khi áp dụng, giữ bản cũ để tự quay lại nếu
bản mới lỗi, và ghi nhật ký kèm thông báo tại máy. Cập nhật chỉ thay mã
chương trình, không đụng ghép nối, quyền đã cấp hay nút Dừng/Khóa. Chủ máy tắt
được tự động cập nhật tại máy bất cứ lúc nào.

Vai trò của Muse: **không tự đẩy bản cập nhật không có chữ ký**, không gửi mã
agent qua đường điều khiển, không tắt cơ chế kiểm chữ ký. Khi chủ máy hỏi về
phiên bản, đọc phiên bản từ `ping` và báo đúng số đó; thấy bản mới chưa áp
dụng thì nói rõ đang chờ máy rảnh hoặc chủ máy đã tắt tự động cập nhật.

## Nhật ký và bộ nhớ ứng dụng

- Sau mỗi việc trên máy, ghi nhật ký ngắn: đã làm gì, cách nào chạy được,
  cách nào hỏng và vì sao, đường tắt lần sau. Trước việc tương tự, đọc nhật
  ký cũ trước.
- Trước khi điều khiển một ứng dụng, đọc file của ứng dụng đó trong
  `app-memory/` (bắt đầu từ `INDEX.md`). Làm xong, ghi thêm điều mới đã kiểm
  chứng trên máy thật kèm ngày và phiên bản ứng dụng: nút ở đâu, nút làm gì,
  hay dùng cùng nút nào, công thức phối hợp. Không ghi nội dung riêng tư của
  chủ máy vào bộ nhớ ứng dụng, không chép phỏng đoán từ web thành sự thật.
- Ứng dụng mới: tạo file mới từ mẫu trong `app-memory/INDEX.md` và thêm một
  dòng vào mục lục.

## Báo cáo kết quả

Báo đúng phần đã làm kèm bằng chứng kiểm chứng (kết quả ping, ảnh chụp, trạng
thái thật sau thao tác). Phần chưa kiểm được trên máy thật thì nói thẳng là
chưa kiểm. Việc bị chặn (Dừng, Khóa, ứng dụng nhạy cảm, máy ngoại tuyến) báo
ngay kèm bước chủ máy cần làm, không im lặng chờ.
