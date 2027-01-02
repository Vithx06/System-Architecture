# Bài 3 - Nhận dữ liệu qua POST và lưu trạng thái trên RAM

## 1. Mô hình Client - Server

- **Client** gửi yêu cầu đến server và nhận phản hồi.
- **Server** tiếp nhận yêu cầu từ client, xử lý và trả kết quả.


## 2. Mục tiêu bài tập

Xử lý yêu cầu `POST` gửi dữ liệu JSON để cập nhật số dư ví điện tử lưu tạm trên RAM và trả về mã trạng thái phù hợp.

Lý do lưu `wallet = {"balance": 1000000}` dưới dạng `dict`:

- Cập nhật trực tiếp `wallet["balance"]` bên trong hàm mà không cần khai báo `global`.
- Truyền thẳng `wallet` vào `send_json` để trả dữ liệu đúng cấu trúc JSON.
- Dễ mở rộng thêm các trường mới (như chủ ví, đơn vị tiền tệ) về sau.

## 3. Giải thích mã nguồn

### 3.1. Khởi tạo ví trên RAM

```python
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

wallet = {"balance": 1000000}
```

- `http.server`: thư viện chuẩn của Python cung cấp `HTTPServer` (mở cổng lắng nghe) và `BaseHTTPRequestHandler` (lớp nền xử lý HTTP).
- `json`: thư viện chuẩn dùng để chuyển đổi qua lại giữa chuỗi JSON (truyền qua mạng) và `dict` trong Python.
- `wallet`: đặt bên ngoài `class Server` để giữ dữ liệu dùng chung trên RAM. Do `HTTPServer` tạo đối tượng `Server` mới cho từng yêu cầu, đặt biến ngoài lớp giúp số dư được duy trì giữa các lần gọi.

### 3.2. Xử lý yêu cầu `GET` (`do_GET`)

```python
def do_GET(self):
    if self.path == "/wallet":
        self.send_json(200, wallet)
    else:
        self.send_json(404, {"error": "Not Found"})
```

- `do_GET`: tên hàm theo quy ước của `BaseHTTPRequestHandler`, tự động chạy khi server nhận yêu cầu `GET`.
- `self.path`: đường dẫn mà client gửi tới. Nếu khớp `/wallet` thì trả về mã `200` kèm trạng thái `wallet` hiện tại; mọi đường dẫn khác trả về mã `404`.

### 3.3. Xử lý yêu cầu `POST` (`do_POST`)

```python
def do_POST(self):
    if self.path == "/deposit":
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length).decode("utf-8"))
        amount = body.get("amount", 0)

        if amount <= 0:
            self.send_json(400, {"error": "Số tiền phải lớn hơn 0"})
            return

        wallet["balance"] += amount
        self.send_json(200, wallet)
    else:
        self.send_json(404, {"error": "Not Found"})
```

- `do_POST`: tự động chạy khi server nhận yêu cầu `POST`.
- `self.headers.get("Content-Length", 0)`: đọc độ dài (tính theo byte) của phần Body từ header `Content-Length` do client gửi kèm; mặc định là `0` nếu không có.
- `self.rfile.read(length)`: đọc đúng số byte đã xác định từ luồng dữ liệu đầu vào (`rfile`).
- `.decode("utf-8")`: giải mã dữ liệu byte sang chuỗi văn bản UTF-8.
- `json.loads(...)`: phân tích chuỗi JSON thành `dict` Python (ví dụ `{"amount": 500000}`).
- `body.get("amount", 0)`: lấy giá trị khóa `"amount"`, trả về `0` nếu client không truyền trường này.
- `if amount <= 0`: kiểm tra tính hợp lệ; nếu số tiền nhỏ hơn hoặc bằng `0` thì trả lỗi `400` và dùng `return` để dừng hàm, không cộng vào số dư.
- `wallet["balance"] += amount`: cộng số tiền hợp lệ vào số dư trên RAM rồi trả về mã `200` kèm ví mới.

### 3.4. Đóng gói phản hồi JSON (`send_json`)

```python
def send_json(self, status_code, data):
    self.send_response(status_code)
    self.send_header("Content-Type", "application/json; charset=utf-8")
    self.end_headers()
    self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))
```

- `send_response(status_code)`: ghi dòng trạng thái HTTP (ví dụ `200 OK`, `400 Bad Request`, `404 Not Found`).
- `send_header(...)`: khai báo nội dung phản hồi là định dạng JSON và mã hóa ký tự UTF-8 để hiển thị đúng tiếng Việt.
- `end_headers()`: ghi dòng trống phân cách, kết thúc phần header để chuẩn bị gửi phần Body.
- `json.dumps(data, ensure_ascii=False)`: chuyển `dict` Python thành chuỗi JSON và giữ nguyên ký tự tiếng Việt thay vì chuyển sang mã thoát `\u...`.
- `.encode("utf-8")` và `self.wfile.write(...)`: chuyển chuỗi JSON thành byte rồi ghi vào luồng dữ liệu đầu ra (`wfile`) gửi về client.

### 3.5. Khởi chạy máy chủ

```python
if __name__ == "__main__":
    may_chu = HTTPServer(("127.0.0.1", 8002), Server)
    print("Server đang chạy tại http://127.0.0.1:8002")
    may_chu.serve_forever()
```

- `if __name__ == "__main__"`: đảm bảo khối khởi chạy chỉ thực thi khi chạy trực tiếp tệp `app.py`, không tự bật server nếu tệp bị `import` từ nơi khác.
- `HTTPServer(("127.0.0.1", 8002), Server)`: khởi tạo máy chủ lắng nghe tại địa chỉ máy cục bộ `127.0.0.1`, cổng `8002`, sử dụng lớp `Server` để xử lý từng yêu cầu đến.
- `may_chu.serve_forever()`: giữ chương trình chạy trong vòng lặp chờ yêu cầu liên tục cho đến khi dừng bằng `Ctrl+C`.

## 4. Cách chạy và kiểm thử

### 4.1. Cách chạy

Mở PowerShell tại thư mục gốc của repo và chạy lệnh sau.

```powershell
python Lab03-020127/app.py
```

Giữ terminal mở. Server lắng nghe tại `http://127.0.0.1:8002`.

### 4.2. Kiểm thử bằng Thunder Client

**Thunder Client** là extension kiểm thử API chạy trực tiếp trong VS Code, hỗ trợ gửi các phương thức HTTP (`GET`, `POST`, ...) kèm dữ liệu JSON trong phần Body và xem nhanh mã trạng thái, header cũng như nội dung phản hồi.

Mở Thunder Client ở thanh bên trái VS Code, chọn **New Request**, điền phương thức, URL (gắn sau `http://127.0.0.1:8002`) và phần **Body** (chọn **JSON** với yêu cầu `POST`), sau đó nhấn **Send** và đối chiếu kết quả theo thứ tự:

| Phương thức và đường dẫn | Body (JSON) | Mã HTTP mong đợi | Kết quả mong đợi |
| --- | --- | --- | --- |
| `GET /wallet` | *(trống)* | `200` | `{"balance": 1000000}` |
| `POST /deposit` | `{"amount": 500000}` | `200` | `{"balance": 1500000}` |
| `GET /wallet` | *(trống)* | `200` | `{"balance": 1500000}` |
| `POST /deposit` | `{"amount": -100}` hoặc `{}` | `400` | `{"error": "Số tiền phải lớn hơn 0"}` |
| `GET /abc` hoặc `POST /abc` | *(trống)* hoặc `{"amount": 100}` | `404` | `{"error": "Not Found"}` |
| Tắt server (`Ctrl+C`), chạy lại rồi gọi `GET /wallet` | *(trống)* | `200` | Quay về `{"balance": 1000000}` |

## 5. Kết quả đạt được

- Đọc dữ liệu JSON từ phần Body của yêu cầu `POST` thông qua `Content-Length` và `rfile`.
- Kiểm tra dữ liệu đầu vào (`amount > 0`) trước khi thay đổi trạng thái.
- Lưu và cập nhật dữ liệu dùng chung trên RAM giữa nhiều lượt yêu cầu.

## 6. Hạn chế

- Dữ liệu chỉ nằm trên RAM nên khi tắt hoặc khởi động lại server, số dư vừa nạp bị mất hết.
- Chưa xử lý ngoại lệ khi client gửi chuỗi không đúng cú pháp JSON.
