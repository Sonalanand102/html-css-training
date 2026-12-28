from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        print("Method:", self.command)
        print("Path:", self.path)
        print("Headers:", self.headers)

        self.send_response(200)
        self.end_headers()

        self.wfile.write(b"Request received")