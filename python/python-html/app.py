from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)

        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )

        self.end_headers()

        self.wfile.write(b"<h1>Hello from Python Server!</h1><p>Learning backend development!</p>")


server = HTTPServer(
    ("localhost", 8000),
    MyHandler
)

print("server is running on http://localhost:8000")

server.serve_forever()

