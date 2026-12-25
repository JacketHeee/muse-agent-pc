# Mục lục bộ nhớ ứng dụng (đọc file này trước, rồi đọc file của app)

Đây là mẫu trống cho máy của chủ máy. Muse tự ghi dần khi dùng: mỗi ứng dụng
một file riêng trong thư mục này, và thêm một dòng vào bảng dưới. Chỉ ghi điều
đã kiểm chứng trên máy thật, kèm ngày và phiên bản ứng dụng. Không ghi nội
dung riêng tư của chủ máy (tin nhắn, tài liệu, tài khoản) vào bộ nhớ ứng dụng.

| App | File | Tóm tắt một dòng | Cập nhật |
|---|---|---|---|
| _(chưa có — Muse ghi thêm khi điều khiển ứng dụng đầu tiên)_ | | | |

## Quy ước ghi file của một ứng dụng

Mỗi file ứng dụng gồm các mục sau, ghi ngắn gọn theo sự thật đã kiểm:

- **Phiên bản đã kiểm:** tên ứng dụng, phiên bản, ngày kiểm trên máy thật.
- **Bản đồ giao diện:** từng nút/thành phần quan trọng gồm ba cột — ở đâu
  (tên/định danh UIA hoặc vùng màn hình), làm gì, hay dùng cùng nút nào.
  Ghi rõ ứng dụng lộ cây giao diện (UIA) tới đâu; phần nào chỉ bấm được bằng
  chuột/phím ảo hoặc tọa độ kèm ảnh chụp.
- **Công thức phối hợp:** mục tiêu → chuỗi bước → thông số → cách tự kiểm kết
  quả. Chỉ ghi công thức đã chạy thật thành công.
- **Bẫy đã gặp:** ô nhập còn chữ cũ, lần gõ đầu bị hụt, hộp thoại hay hiện,
  nút không nhận chuột ảo… kèm cách tránh.
- **Chưa kiểm:** phần chưa thử trên máy thật, ghi rõ để lần sau không coi là
  đã biết.

## Quy ước chung

- Trước khi điều khiển một ứng dụng, đọc file của ứng dụng đó; làm xong ghi
  thêm điều mới học được. Ứng dụng mới thì tạo file mới và thêm dòng vào bảng.
- Không chép phỏng đoán từ web thành sự thật trong bộ nhớ này; điều chưa kiểm
  trên máy thật phải nằm ở mục "Chưa kiểm".
- Hồ sơ toàn máy (cấu hình, ứng dụng đã cài, đường điều khiển từng năng lực)
  ghi thành một file riêng khi đã dò thật, không ghi số sê-ri, khóa hay mật khẩu.
