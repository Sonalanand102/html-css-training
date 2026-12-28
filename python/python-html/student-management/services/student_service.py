
import json
import uuid

from pathlib import Path


# =========================================
# FILE CONFIGURATION
# =========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "students.json"


# =========================================
# READ ALL STUDENTS
# =========================================

def get_all_students():

    if not DATA_FILE.exists():
        return []

    try:

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            students = json.load(file)

        if not isinstance(students, list):
            raise ValueError("Student data must be a list")

        return students

    except json.JSONDecodeError as error:

        raise ValueError("Invalid JSON data") from error


# =========================================
# SAVE STUDENTS
# =========================================

def save_students(students):

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    temp_file = DATA_FILE.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as file:

        json.dump(
            students,
            file,
            indent=4
        )

    temp_file.replace(DATA_FILE)


# =========================================
# VALIDATE STUDENT
# =========================================

def validate_student(name, email, age):

    name = name.strip()
    email = email.strip()
    age = age.strip()

    if not name:
        raise ValueError("Name is required")

    if len(name) > 100:
        raise ValueError("Name is too long")

    if not email or "@" not in email:
        raise ValueError("Enter a valid email")

    if len(email) > 254:
        raise ValueError("Email is too long")

    try:
        age = int(age)

    except ValueError:
        raise ValueError("Age must be a number")

    if age < 1 or age > 120:
        raise ValueError("Age must be between 1 and 120")

    return {
        "name": name,
        "email": email,
        "age": age
    }


# =========================================
# CREATE STUDENT
# =========================================

def add_student(name, email, age):

    student_data = validate_student(
        name,
        email,
        age
    )

    students = get_all_students() #//list

    student = {
        "id": uuid.uuid4().hex,
        **student_data
    }

    students.append(student)

    save_students(students)

    return student


# =========================================
# READ ONE STUDENT
# =========================================

def get_student(student_id):

    students = get_all_students()

    for student in students:

        if student["id"] == student_id:
            return student

    return None


# =========================================
# UPDATE STUDENT
# =========================================

def update_student(student_id, name, email, age):

    student_data = validate_student(
        name,
        email,
        age
    )

    students = get_all_students()

    for student in students:

        if student["id"] == student_id:

            student.update(student_data)

            save_students(students)

            return student

    return None


# =========================================
# DELETE STUDENT
# =========================================

def delete_student(student_id):

    students = get_all_students()


    updated_students = [
        student
        for student in students
        if student["id"] != student_id
    ]

    if len(updated_students) == len(students):
        return False

    save_students(updated_students)

    return True


# =========================================
# SEARCH STUDENTS
# =========================================

def search_students(keyword):

    students = get_all_students()

    keyword = keyword.strip().lower()

    if not keyword:
        return students

    return [
        student
        for student in students
        if keyword in student["name"].lower()
        or keyword in student["email"].lower()
    ]
