# Bài 2 - Phân biệt đường dẫn và xử lý tham số trên URL

## 1. Mô hình Client - Server

- **Client** gửi yêu cầu đến server và nhận phản hồi.
- **Server** tiếp nhận yêu cầu từ client, xử lý và trả kết quả.

## 2. Mục tiêu bài tập

Xử lý yêu cầu theo đường dẫn và tham số trên URL, trả về JSON kèm mã trạng thái phù hợp.

## 3. Cách chạy và kiểm thử

### 3.1. Cách chạy

Mở PowerShell tại thư mục gốc của repo và chạy lệnh sau.

```powershell
python Lab02-311226/app.py
```

Giữ terminal mở. Server lắng nghe tại `http://127.0.0.1:8001`.

### 3.2. Kiểm thử

Trên Chrome, thêm từng đường dẫn vào sau `http://127.0.0.1:8001`. Đối chiếu mã HTTP trong terminal và nội dung trên Chrome.

| Đường dẫn | Mã HTTP mong đợi | Kết quả mong đợi |
| --- | --- | --- |
| `/` | `200` | `{"message": "Hello World"}` |
| `/health` | `200` | `{"status": "OK"}` |
| `/time` | `200` | Trường `time` chứa ngày giờ hiện tại của máy chạy server |
| `/hello?name=Vinh` | `200` | `{"message": "Xin chào Vinh"}` |
| `/hello?name=An` | `200` | `{"message": "Xin chào An"}` |
| `/hello` hoặc `/hello?name=` | `400` | `{"error": "Thiếu tên"}` |
| `/abc` | `404` | `{"error": "Not Found"}` |

## 4. Kết quả đạt được

- Tách đường dẫn và tham số trên URL.
- Kiểm tra tham số `name` và trả lời chào dưới dạng JSON.
- Phân biệt yêu cầu hợp lệ (`200`), thiếu tên (`400`) và sai đường dẫn (`404`).

## 5. Hạn chế

- Server chỉ xử lý `GET`, chưa hỗ trợ gửi dữ liệu qua `POST`.
