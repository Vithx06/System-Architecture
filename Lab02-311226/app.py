from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from datetime import datetime
import json

class Server(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        path = url.path
        params = parse_qs(url.query)

        print("Path:", path)
        print("Params:", params)

        if path == "/":
            self.send_json(200, {"message": "Hello World"})

        elif path == "/health":
            self.send_json(200, {"status": "OK"})

        elif path == "/time":
            self.send_json(200, {"time": str(datetime.now())})

        elif path == "/hello":
            name = params.get("name", [""])[0].strip()

            if name:
                self.send_json(200, {"message": f"Xin chào {name}"})
            else:
                self.send_json(400, {"error": "Thiếu tên"})

        else:
            self.send_json(404, {"error": "Not Found"})

    def send_json(self, status, data):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))

if __name__ == "__main__":
    dia_chi = ("127.0.0.1", 8001)
    may_chu = HTTPServer(dia_chi, Server)

    print("Server đang chạy tại http://127.0.0.1:8001")
    may_chu.serve_forever()
