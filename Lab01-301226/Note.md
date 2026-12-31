# Bài 1 - Tự bật Server HTTP cơ bản

## 1. Mô hình Client - Server

- **Client** gửi yêu cầu đến server và nhận phản hồi.
- **Server** tiếp nhận yêu cầu từ client, xử lý và trả kết quả.

## 2. Mục tiêu bài tập

Khởi động HTTP server bằng Python và quan sát cách trình duyệt gửi yêu cầu, nhận phản hồi.

## 3. Cách chạy và kiểm thử

### 3.1. Cách chạy

Mở PowerShell tại thư mục gốc của repo và chạy lệnh sau.

```powershell
python Lab01-301226/app.py
```

Giữ terminal mở. Server lắng nghe tại `http://127.0.0.1:8000`.

### 3.2. Kiểm thử

Trên Chrome, thêm từng đường dẫn vào sau `http://127.0.0.1:8000`. Đối chiếu mã HTTP trong terminal và nội dung trên Chrome.

| Thao tác | Mã HTTP mong đợi | Kết quả mong đợi |
| --- | --- | --- |
| Mở `/` | `200` | `Server xin chao :))` |
| Mở `/abc` | `200` | Vẫn hiện `Server xin chao :))` |
| Nhấn `Ctrl+C` ở terminal rồi tải lại trang | Không có | Chrome báo lỗi kết nối |

## 4. Kết quả đạt được

- Xác định địa chỉ IP và cổng server đang lắng nghe.
- Đọc yêu cầu `GET` và mã phản hồi `200` trong log.
- Nhận biết lỗi kết nối khi server dừng.

## 5. Hạn chế

- Server trả cùng một lời chào cho mọi đường dẫn, kể cả `/abc`.
