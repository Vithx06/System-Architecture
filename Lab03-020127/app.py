from http.server import BaseHTTPRequestHandler, HTTPServer
import json

wallet = {"balance": 1000000} # Dùng dict do 3 nguyên nhân ( ghi trong readme)

class Server(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/wallet": # Xem số dư
            self.send_json(200, wallet)
        else:
            self.send_json(404, {"error" : "Not Found"})

    def do_POST(self):
        if self.path == "/deposit": # Nạp tiền vào ví
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            amount = body.get("amount", 0)

            if amount <=0:
                self.send_json(400, {"error": "Số tiền phải lớn hơn 0"})
                return
  
            wallet["balance"] += amount
            self.send_json(200, wallet)
        else:
            self.send_json(404, {"error" : "Not Found"})

    def send_json(self, status_code, data): # Hàm đóng gói phản hồi JSON
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))

if __name__ == "__main__":
    may_chu = HTTPServer(("127.0.0.1", 8002), Server)
    print("Server đang chạy tại http://127.0.0.1:8002")
    may_chu.serve_forever()