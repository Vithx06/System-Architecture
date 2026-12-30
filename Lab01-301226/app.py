from http.server import HTTPServer, BaseHTTPRequestHandler
# Thư viện http.server cung cấp các lớp để tạo một máy chủ HTTP đơn giản. 
# Dùng lớp HTTPServer để tạo một máy chủ HTTP 
# và lớp BaseHTTPRequestHandler để xử lý các yêu cầu HTTP.

class Server(BaseHTTPRequestHandler): # Tạo một lớp Server kế thừa từ Base.. để xử lý các yêu cầu HTTP.
    def do_GET(self):           # Khi có yêu cầu GET, hàm do_GET chạy
        self.send_response(200) # Gửi mã trạng thái 200 OK
        self.end_headers()      # Kết thúc phần header
        self.wfile.write(b"Server xin chao :))") # Gửi phản hồi đến client

print("Server dang chay tai http://127.0.0.1:8000") 
dia_chi = ("127.0.0.1", 8000)          # Chọn chỗ đứng (máy này, cổng 8000)
may_chu = HTTPServer(dia_chi, Server)  # Tạo máy chủ và giao "bản hướng dẫn" Server cho nó
may_chu.serve_forever()                # Bật máy chủ lên và ngồi chờ khách mãi mãi ( Hủy ở terminal bằng Ctrl+C)

# Tương đương đoạn sau: HTTPServer(("127.0.0.1", 8000), Server).serve_forever()
