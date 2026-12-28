from http.server import HTTPServer, BaseHTTPRequestHandler

from urllib.parse import urlparse, parse_qs

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        parsed = urlparse(self.path)

        params = parse_qs(parsed.query)


        print(params.get("name"))
        name = params.get("name", ["Guest"])[0]
        age = params.get("age", [0])[0]

        response = f"Hello {name}, I am {age} years old."

        self.send_response(200)

        self.send_header(
            "Content-Type",
            "text/plain; charset=utf-8"
        )

        self.end_headers()

        self.wfile.write(response.encode("utf-8"))


server = HTTPServer(
    ("localhost", 8000),
    MyHandler
)

print("server is running on http://localhost:8000")

server.serve_forever()

