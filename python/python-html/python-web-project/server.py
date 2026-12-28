from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
# from urllib.parse import urlparse, parse_qs

# Note : read_bytes() -> Images, PDFs, audio, binary files
# read_text() -> Text files, JSON, source code

# url = "/search?keyword=6&gender=female"

# parsed_url = urlparse(url)

# print(parsed_url.path)

# query_params = parse_qs(parsed_url.query)

# print(query_params)

BASE_DIR = Path(__file__).resolve().parent


# class MyHandler(BaseHTTPRequestHandler):

#     def do_GET(self):

#         if self.path == "/":
#             file_path = BASE_DIR / "templates" / "index.html"
#             content_type = "text/html; charset=utf-8"

#         elif self.path == "/static/style.css":
#             file_path = BASE_DIR / "static" / "style.css"
#             content_type = "text/css; charset=utf-8"

#         else:
#             self.send_error(404, "Page Not Found")
#             return

#         print("Method:", self.command)
#         print("Path:", self.path)
#         print("Headers:", self.headers)

#         print("====================")

        

#         content = file_path.read_bytes()

#         self.send_response(200)

#         self.send_header("Content-Type", content_type)

#         self.end_headers()

#         self.wfile.write(content)

from urllib.parse import parse_qs

class MyHandler(BaseHTTPRequestHandler):

    def do_POST(self):

        if self.path != "/register":
            self.send_error(404)
            return

        content_length = int(
            self.headers.get("Content-Length", 0)
        )

        body = self.rfile.read(content_length)

        form_data = parse_qs(
            body.decode("utf-8")
        )

        name = form_data.get("name", [""])[0]
        email = form_data.get("email", [""])[0]
        age = form_data.get("age", [""])[0]

        response = f"""
        <html>
            <body>
                <h1>Registration Successful!</h1>
                <p>Name: {name}</p>
                <p>Email: {email}</p>
                <p>Age: {age}</p>
            </body>
        </html>
        """

        self.send_response(200)

        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )

        self.end_headers()

        self.wfile.write(
            response.encode("utf-8")
        )

server = HTTPServer(("localhost", 8000), MyHandler)

server.serve_forever()