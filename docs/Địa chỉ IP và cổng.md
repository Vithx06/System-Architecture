# Địa chỉ IP và cổng (Port)

## Khái niệm cơ bản

| Thành phần | Vai trò | Ví dụ |
| --- | --- | --- |
| Địa chỉ IP | Định danh một thiết bị trên mạng | `127.0.0.1` |
| Cổng (Port) | Định danh một tiến trình hoặc dịch vụ đang chạy trên thiết bị đó | `8000` |

Kết hợp dạng `IP:Port` (ví dụ `127.0.0.1:8000`) xác định chính xác dịch vụ cần kết nối. Địa chỉ IP tương ứng với địa chỉ tòa nhà, còn cổng tương ứng với số phòng bên trong tòa nhà.

## Các địa chỉ IP thường gặp khi phát triển

| Địa chỉ | Ý nghĩa | Phạm vi truy cập |
| --- | --- | --- |
| `127.0.0.1` (`localhost`) | Địa chỉ loopback, trỏ về chính máy hiện tại | Chỉ các ứng dụng trên cùng máy |
| `0.0.0.0` | Lắng nghe trên mọi giao diện mạng của máy | Máy hiện tại và các thiết bị khác cùng mạng (qua IP LAN) |
| `192.168.x.x` | Địa chỉ IP nội bộ (LAN) | Các thiết bị trong cùng mạng Wi-Fi hoặc Ethernet |

Khi chạy thử trên máy cá nhân, `127.0.0.1` được ưu tiên vì an toàn, không phụ thuộc kết nối mạng và luôn cố định.

## Phân nhóm cổng (0 - 65535)

| Khoảng cổng | Phân loại | Đặc điểm |
| --- | --- | --- |
| `0` - `1023` | Cổng hệ thống (Well-known) | Dành sẵn cho giao thức chuẩn (HTTP: `80`, HTTPS: `443`, SSH: `22`). Thường cần quyền quản trị để mở. |
| `1024` - `49151` | Cổng đăng ký (Registered) | Thường dùng cho ứng dụng người dùng và môi trường phát triển (`3000`, `5000`, `8000`, `8080`). |
| `49152` - `65535` | Cổng động (Ephemeral) | Hệ điều hành cấp tạm thời cho phía client khi tạo kết nối ra ngoài. |
