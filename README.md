# Tự học Kiến trúc hệ thống

## Danh sách bài thực hành

| Lab | Chủ đề | Kiến thức |
| --- | --- | --- |
| [Lab 01](./Lab01-301226/) | Tự bật Server HTTP cơ bản | **Kiến trúc:** Client - Server cơ bản<br>- Địa chỉ IP cục bộ (`127.0.0.1`) và cổng (`8000`)<br>- Khởi tạo HTTP server bằng thư viện chuẩn `http.server`<br>- Luồng xử lý `GET` và cấu trúc phản hồi HTTP (`200`, header, body dạng byte) |
| [Lab 02](./Lab02-311226/) | Phân biệt đường dẫn và xử lý tham số trên URL | **Kiến trúc:** Client - Server có định tuyến (Routing) và API JSON<br>- Tách đường dẫn (`path`) và tham số URL (`query string`) bằng `urlparse`, `parse_qs`<br>- Trả dữ liệu JSON với header `Content-Type: application/json; charset=utf-8`<br>- Phân biệt mã trạng thái `200`, `400`, `404` |
| [Lab 03](./Lab03-020127/) | Nhận dữ liệu qua POST và lưu trạng thái trên RAM | **Kiến trúc:** Client - Server lưu trạng thái tạm trên RAM (Stateful in-memory)<br>- Xử lý yêu cầu `POST` (`do_POST`)<br>- Đọc JSON từ phần Body qua `Content-Length` và `rfile`<br>- Lưu dữ liệu dùng chung trên RAM và hạn chế mất dữ liệu khi tắt server<br>- Kiểm thử API bằng Thunder Client |
| [Lab 04](./Lab04-020127/) | Tách Frontend - Backend cho ứng dụng quy đổi tiền tệ | **Kiến trúc:** Tách biệt Frontend và Backend chạy trên 2 cổng độc lập<br>- Tách giao diện hiển thị (HTML/JS) khỏi logic nghiệp vụ và bảng tỷ giá (Python API)<br>- Gọi API từ trình duyệt sang server khác cổng bằng `fetch`<br>- Cơ chế `CORS` (`Access-Control-Allow-Origin`) và yêu cầu preflight `OPTIONS`<br>- Bắt lỗi dữ liệu đầu vào bằng `try / except` để trả `400` an toàn |