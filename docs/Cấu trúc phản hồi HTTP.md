# Cấu trúc phản hồi HTTP

Một phản hồi HTTP (HTTP Response) từ server gửi về client gồm 4 phần theo đúng thứ tự:

1. **Dòng trạng thái (Status Line)**
2. **Tiêu đề (Headers)**
3. **Dòng trống phân cách**
4. **Phần thân dữ liệu (Body)**

## Chi tiết từng phần

| Phần | Nội dung | Vai trò |
| --- | --- | --- |
| Status Line | `HTTP/1.1 200 OK` | Gồm phiên bản giao thức, mã trạng thái và cụm từ mô tả ngắn. |
| Headers | Các cặp `Tên: Giá trị` trên từng dòng | Chứa thông tin bổ sung về phản hồi (định dạng dữ liệu, độ dài, bộ nhớ đệm, cookie). |
| Dòng trống | `\r\n` | Đánh dấu kết thúc phần Headers và bắt đầu phần Body. |
| Body | Nội dung dữ liệu thô dạng byte | Chứa kết quả chính gửi về cho client (HTML, JSON, văn bản, hình ảnh). Có thể để trống. |

## Một số Header phổ biến

| Header | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| `Content-Type` | Kiểu dữ liệu của phần Body | `application/json`, `text/html; charset=utf-8` |
| `Content-Length` | Độ dài phần Body tính theo byte | `19` |
| `Date` | Thời điểm server tạo phản hồi | `Wed, 30 Dec 2026 15:45:00 GMT` |
| `Location` | Địa chỉ mới khi chuyển hướng (`3xx`) | `/login` |
| `Set-Cookie` | Yêu cầu trình duyệt lưu cookie | `session=abc123; HttpOnly` |

## Minh họa thực tế

```http
HTTP/1.1 200 OK
Content-Type: text/plain; charset=utf-8
Content-Length: 19

Server xin chao :))
```
