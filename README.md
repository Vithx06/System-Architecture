# Tự học Kiến trúc hệ thống

## Danh sách bài thực hành

| Bài thực hành | Kiến thức |
| --- | --- |
| [**Lab 01**](./Lab01-301226/)<br>Tự bật Server HTTP cơ bản | **Kiến trúc:** Client - Server cơ bản<br>• IP cục bộ (`127.0.0.1`) và cổng (`8000`)<br>• Khởi tạo HTTP server bằng `http.server`<br>• Luồng `GET` và cấu trúc phản hồi HTTP (`200`, header, body byte) |
| [**Lab 02**](./Lab02-311226/)<br>Định tuyến đường dẫn và tham số URL | **Kiến trúc:** Client - Server có định tuyến và API JSON<br>• Tách `path` và `query string` bằng `urlparse`, `parse_qs`<br>• Trả JSON với `Content-Type: application/json; charset=utf-8`<br>• Phân biệt mã trạng thái `200`, `400`, `404` |
| [**Lab 03**](./Lab03-020127/)<br>Nhận dữ liệu POST và lưu trạng thái trên RAM | **Kiến trúc:** Client - Server có trạng thái tạm trên RAM<br>• Xử lý `POST` (`do_POST`), đọc Body qua `Content-Length` và `rfile`<br>• Lưu trạng thái dùng chung trên RAM và hạn chế mất dữ liệu khi tắt server<br>• Kiểm thử API bằng Thunder Client |
| [**Lab 04**](./Lab04-020127/)<br>Tách Frontend - Backend quy đổi tiền tệ | **Kiến trúc:** Tách Frontend và Backend trên 2 cổng độc lập<br>• Tách giao diện (HTML/JS) khỏi logic nghiệp vụ và tỷ giá (Python API)<br>• Gọi API khác cổng từ trình duyệt bằng `fetch`<br>• Cơ chế `CORS` (`Access-Control-Allow-Origin`) và preflight `OPTIONS`<br>• Bắt lỗi đầu vào (`try / except`) để trả `400` an toàn |
