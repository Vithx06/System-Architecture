# Mã trạng thái HTTP thường gặp

## 1xx - Phản hồi tạm thời

| Mã | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| `100 Continue` | Server đã nhận phần tiêu đề (header) và cho phép client gửi tiếp phần dữ liệu (body). | Trước khi tải tệp lớn, client gửi tiêu đề kiểm tra trước và nhận tín hiệu cho phép bắt đầu truyền dữ liệu. |
| `101 Switching Protocols` | Server đồng ý chuyển sang giao thức khác trên kết nối hiện tại. | Ứng dụng chat nâng cấp kết nối từ HTTP/1.1 sang WebSocket. |

## 2xx - Thành công

| Mã | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| `200 OK` | Yêu cầu được xử lý thành công. | Mở trang sản phẩm và nhận đầy đủ nội dung trang. |
| `201 Created` | Yêu cầu thành công và một tài nguyên mới đã được tạo trên server. | Đặt hàng thành công, server tạo đơn hàng mới và trả về mã đơn. |
| `204 No Content` | Yêu cầu được xử lý thành công nhưng phản hồi không chứa phần thân dữ liệu (body). | Xóa một địa chỉ giao hàng thành công; server chỉ xác nhận hoàn tất mà không cần trả về dữ liệu. |

## 3xx - Chuyển hướng

| Mã | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| `301 Moved Permanently` | Tài nguyên đã chuyển vĩnh viễn sang địa chỉ mới; các lần truy cập sau nên dùng địa chỉ này. | Đường dẫn trang tin đổi hẳn từ `/news` sang `/tin-tuc`. |
| `302 Found` | Tài nguyên tạm thời chuyển sang địa chỉ khác; các lần truy cập sau vẫn dùng địa chỉ cũ. | Mở trang tài khoản khi chưa đăng nhập nên hệ thống tạm chuyển hướng sang trang đăng nhập. |
| `304 Not Modified` | Tài nguyên không thay đổi kể từ lần tải trước; client dùng lại bản lưu trong bộ nhớ đệm (cache). | Trình duyệt tải lại trang, server báo ảnh logo chưa đổi nên trình duyệt dùng lại ảnh đã lưu. |

## 4xx - Lỗi phía client

| Mã | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| `400 Bad Request` | Yêu cầu sai cú pháp hoặc chứa dữ liệu không hợp lệ nên server không thể xử lý. | Client gửi dữ liệu JSON thiếu dấu ngoặc đóng `}` hoặc thiếu trường bắt buộc. |
| `401 Unauthorized` | Chưa xác thực danh tính hoặc thông tin đăng nhập (phiên, token) không hợp lệ. | Mở lịch sử đơn hàng khi chưa đăng nhập hoặc phiên đăng nhập đã hết hạn. |
| `403 Forbidden` | Đã xác thực danh tính nhưng tài khoản không có quyền truy cập tài nguyên này. | Đăng nhập bằng tài khoản nhân viên nhưng truy cập trang chỉ dành cho quản trị viên. |
| `404 Not Found` | Không tìm thấy tài nguyên tại địa chỉ được yêu cầu. | Mở liên kết đến bài viết đã bị xóa hoặc nhập sai đường dẫn URL. |
| `405 Method Not Allowed` | Đường dẫn tồn tại nhưng không hỗ trợ phương thức HTTP vừa gửi. | Gửi yêu cầu `DELETE` đến đường dẫn chỉ hỗ trợ phương thức `GET`. |
| `409 Conflict` | Yêu cầu xung đột với trạng thái hiện tại của tài nguyên trên server. | Hai người cùng đặt một ghế; yêu cầu thứ nhất thành công nên yêu cầu thứ hai bị từ chối vì ghế đã có người đặt. |
| `429 Too Many Requests` | Client gửi quá nhiều yêu cầu trong một khoảng thời gian, vượt quá giới hạn cho phép. | Hệ thống giới hạn 60 yêu cầu mỗi phút; yêu cầu thứ 61 trong phút đó bị từ chối. |

## 5xx - Lỗi phía server

| Mã | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| `500 Internal Server Error` | Server gặp lỗi nội bộ không mong muốn khi xử lý yêu cầu. | Mã nguồn trên server phát sinh ngoại lệ (exception) khi tính tổng tiền nên không tạo được hóa đơn. |
| `502 Bad Gateway` | Máy chủ trung gian (gateway hoặc proxy) nhận phản hồi không hợp lệ từ máy chủ xử lý phía sau. | API Gateway chuyển tiếp yêu cầu nhưng dịch vụ đơn hàng phía sau bị sập đột ngột hoặc trả về phản hồi sai chuẩn HTTP. |
| `503 Service Unavailable` | Server tạm thời không sẵn sàng xử lý yêu cầu do đang bảo trì hoặc quá tải. | Trang bán hàng tạm ngưng để bảo trì hoặc lượng truy cập tăng đột biến gây quá tải. |
| `504 Gateway Timeout` | Máy chủ trung gian (gateway hoặc proxy) hết thời gian chờ nhưng máy chủ xử lý phía sau chưa phản hồi. | API Gateway chờ tối đa 5 giây nhưng dịch vụ đơn hàng xử lý quá lâu và không kịp trả kết quả. |
