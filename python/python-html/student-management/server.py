
from http.server import HTTPServer, BaseHTTPRequestHandler

from urllib.parse import urlparse, parse_qs

from pathlib import Path

import html

from services.student_service import (
    add_student,
    get_all_students,
    get_student,
    update_student,
    delete_student,
    search_students
)


# =========================================
# PROJECT CONFIGURATION
# =========================================

BASE_DIR = Path(__file__).resolve().parent

TEMPLATE_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"

INDEX_FILE = TEMPLATE_DIR / "index.html"
CSS_FILE = STATIC_DIR / "style.css"

MAX_BODY_SIZE = 1024 * 1024


# =========================================
# HTTP REQUEST HANDLER
# =========================================

class StudentHandler(BaseHTTPRequestHandler):

    # -------------------------------------
    # SEND RESPONSE
    # -------------------------------------

    def send_content(
        self,
        content,
        content_type="text/html; charset=utf-8",
        status=200
    ):

        if isinstance(content, str):
            content = content.encode("utf-8")

        self.send_response(status)

        self.send_header("Content-Type", content_type)

        self.send_header(
            "Content-Length",
            str(len(content))
        )

        self.end_headers()

        self.wfile.write(content)


    # -------------------------------------
    # REDIRECT
    # -------------------------------------

    def redirect(self, location):

        self.send_response(303)

        self.send_header("Location", location)

        self.send_header("Content-Length", "0")

        self.end_headers()


    # -------------------------------------
    # ERROR PAGE
    # -------------------------------------

    def send_error_page(self, message, status=400):

        safe_message = html.escape(str(message))

        page = f"""
        <!DOCTYPE html>
        <html>

        <head>

            <title>Error</title>

            <link rel="stylesheet" href="/static/style.css">

        </head>

        <body>

            <div class="container">

                <h1>Something went wrong</h1>

                <p>{safe_message}</p>

                <a href="/">Go Back</a>

            </div>

        </body>

        </html>
        """

        self.send_content(page, status=status)


    # =====================================
    # READ FORM DATA
    # =====================================

    def read_form_data(self):

        content_type = self.headers.get("Content-Type", "")

        if not content_type.lower().startswith(
            "application/x-www-form-urlencoded"
        ):

            raise ValueError("Unsupported form content type")

        try:

            content_length = int(
                self.headers.get("Content-Length", 0)
            )

        except ValueError:

            raise ValueError("Invalid content length")

        if content_length <= 0 or content_length > MAX_BODY_SIZE:

            raise ValueError("Invalid request body size")

        body = self.rfile.read(content_length)

        try:

            decoded_body = body.decode("utf-8")

        except UnicodeDecodeError:

            raise ValueError("Invalid form encoding")

        return parse_qs(
            decoded_body,
            keep_blank_values=True
        )


    # =====================================
    # DYNAMIC HTML: STUDENT LIST
    # =====================================

    def generate_student_list(self, students):

        rows = ""

        if not students:

            rows = """
                <tr>
                    <td colspan="4" class="empty">
                        No students found.
                    </td>
                </tr>
            """

        else:

            for student in students:

                student_id = html.escape(student["id"])
                name = html.escape(student["name"])
                email = html.escape(student["email"])
                age = html.escape(str(student["age"]))

                rows += f"""
                    <tr>

                        <td>{name}</td>

                        <td>{email}</td>

                        <td>{age}</td>

                        <td class="actions">

                            <a
                                href="/students/edit?id={student_id}"
                                class="edit-btn"
                            >
                                Edit
                            </a>

                            <form
                                action="/students/delete"
                                method="POST"
                            >

                                <input
                                    type="hidden"
                                    name="id"
                                    value="{student_id}"
                                >

                                <button
                                    type="submit"
                                    class="delete-btn"
                                >
                                    Delete
                                </button>

                            </form>

                        </td>

                    </tr>
                """

        return f"""
        <!DOCTYPE html>
        <html>

        <head>

            <title>Student Management</title>

            <link rel="stylesheet" href="/static/style.css">

        </head>

        <body>

            <div class="container wide">

                <h1>Student Management</h1>

                <p>Manage all registered students</p>

                <p>Total Students: {len(students)}</p>

                <a href="/" class="primary-link">
                    + Add New Student
                </a>


                <form
                    action="/students/search"
                    method="GET"
                    class="search-form"
                >

                    <input
                        type="text"
                        name="keyword"
                        placeholder="Search by name or email"
                    >

                    <button type="submit">
                        Search
                    </button>

                </form>


                <div class="table-wrapper">

                    <table>

                        <thead>

                            <tr>

                                <th>Name</th>
                                <th>Email</th>
                                <th>Age</th>
                                <th>Actions</th>

                            </tr>

                        </thead>

                        <tbody>

                            {rows}

                        </tbody>

                    </table>

                </div>


                <a href="/students" class="secondary-link">
                    Show All Students
                </a>

            </div>

        </body>

        </html>
        """


    # =====================================
    # DYNAMIC HTML: EDIT STUDENT
    # =====================================

    def generate_edit_page(self, student):

        student_id = html.escape(student["id"])
        name = html.escape(student["name"])
        email = html.escape(student["email"])
        age = html.escape(str(student["age"]))

        return f"""
        <!DOCTYPE html>
        <html>

        <head>

            <title>Edit Student</title>

            <link rel="stylesheet" href="/static/style.css">

        </head>

        <body>

            <div class="container">

                <h1>Edit Student</h1>

                <form action="/students/update" method="POST">

                    <input
                        type="hidden"
                        name="id"
                        value="{student_id}"
                    >

                    <div class="form-group">

                        <label>Full Name</label>

                        <input
                            type="text"
                            name="name"
                            value="{name}"
                            required
                        >

                    </div>


                    <div class="form-group">

                        <label>Email Address</label>

                        <input
                            type="email"
                            name="email"
                            value="{email}"
                            required
                        >

                    </div>


                    <div class="form-group">

                        <label>Age</label>

                        <input
                            type="number"
                            name="age"
                            value="{age}"
                            min="1"
                            max="120"
                            required
                        >

                    </div>


                    <button type="submit">
                        Update Student
                    </button>

                </form>

                <a href="/students" class="secondary-link">
                    Back to Students
                </a>

            </div>

        </body>

        </html>
        """


    # =====================================
    # HANDLE GET REQUESTS
    # =====================================

    def do_GET(self):

        parsed_url = urlparse(self.path)

        path = parsed_url.path

        try:

            # HOME PAGE
            if path == "/":

                content = INDEX_FILE.read_bytes()

                self.send_content(content)


            # CSS FILE
            elif path == "/static/style.css":

                content = CSS_FILE.read_bytes()

                self.send_content(
                    content,
                    "text/css; charset=utf-8"
                )


            # VIEW ALL STUDENTS
            elif path == "/students":

                students = get_all_students()

                page = self.generate_student_list(students)

                self.send_content(page)


            # SEARCH STUDENTS
            elif path == "/students/search":

                params = parse_qs(parsed_url.query)

                keyword = params.get("keyword", [""])[0]

                students = search_students(keyword)

                page = self.generate_student_list(students)

                self.send_content(page)


            # EDIT PAGE
            elif path == "/students/edit":

                params = parse_qs(parsed_url.query)

                student_id = params.get("id", [""])[0]

                student = get_student(student_id)

                if student is None:

                    self.send_error_page(
                        "Student not found",
                        404
                    )

                    return

                page = self.generate_edit_page(student)

                self.send_content(page)


            # UNKNOWN PAGE
            else:

                self.send_error_page(
                    "Page not found",
                    404
                )


        except (OSError, ValueError, KeyError, TypeError) as error:

            self.send_error_page(str(error), 500)


    # =====================================
    # HANDLE POST REQUESTS
    # =====================================

    def do_POST(self):

        try:

            form_data = self.read_form_data()

            # Parse the request path separately
            path = urlparse(self.path).path


            # ---------------------------------
            # CREATE STUDENT
            # ---------------------------------

            if path == "/students/create":

                name = form_data.get("name", [""])[0]

                email = form_data.get("email", [""])[0]

                age = form_data.get("age", [""])[0]

                add_student(name, email, age)

                self.redirect("/students")


            # ---------------------------------
            # UPDATE STUDENT
            # ---------------------------------

            elif path == "/students/update":

                student_id = form_data.get("id", [""])[0]

                name = form_data.get("name", [""])[0]

                email = form_data.get("email", [""])[0]

                age = form_data.get("age", [""])[0]

                updated = update_student(
                    student_id,
                    name,
                    email,
                    age
                )

                if updated is None:

                    self.send_error_page(
                        "Student not found",
                        404
                    )

                    return

                self.redirect("/students")


            # ---------------------------------
            # DELETE STUDENT
            # ---------------------------------

            elif path == "/students/delete":

                student_id = form_data.get("id", [""])[0]

                deleted = delete_student(student_id)

                if not deleted:

                    self.send_error_page(
                        "Student not found",
                        404
                    )

                    return

                self.redirect("/students")


            # ---------------------------------
            # UNKNOWN ROUTE
            # ---------------------------------

            else:

                self.send_error_page(
                    "Invalid POST route",
                    404
                )


        except ValueError as error:

            self.send_error_page(str(error), 400)

        except (OSError, KeyError, TypeError) as error:

            self.send_error_page(str(error), 500)


# =========================================
# START SERVER
# =========================================

if __name__ == "__main__":

    server = HTTPServer(
        ("localhost", 8000),
        StudentHandler
    )

    print("====================================")
    print(" STUDENT MANAGEMENT SYSTEM")
    print(" Server: http://localhost:8000")
    print("====================================")

    try:

        server.serve_forever()

    except KeyboardInterrupt:

        print("\nServer stopped.")

    finally:

        server.server_close()
