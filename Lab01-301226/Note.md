# Bài 1 - Tự bật Server HTTP cơ bản

## 1. Mô hình Client - Server

- **Server**: Chương trình chạy ở một địa chỉ, mở cổng và chờ yêu cầu (`127.0.0.1:8000`).
- **Client**: Gửi yêu cầu tới server và nhận kết quả (trình duyệt Chrome).

## 2. Cách chạy và kiểm tra

1. Chạy server:

   ```powershell
   python Lab01-301226/app.py
   ```

2. Mở `http://127.0.0.1:8000` trên Chrome → hiện `Server xin chao :))`, terminal in log `GET / HTTP/1.1` kèm mã `200`.
3. Nhấn `Ctrl + C` ở terminal để tắt server → tải lại Chrome sẽ mất kết nối.
