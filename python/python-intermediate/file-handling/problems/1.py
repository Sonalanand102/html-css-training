# Build a simple program that stores student names in a text file.

# The application should support:
# 1. Add a student.
# 2. Display all students.
# 3. Search for a student.
# 4. Count the number of students.
# 5. Handle a missing file.
# 6. Preserve previous records when adding a student.

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

STUDENT_FILE = DATA_DIR / "students.txt"

DATA_DIR.mkdir(parents=True, exist_ok=True)

# =================================
# ADD STUDENT
# =================================

def add_student(name):

    student = input("Enter student name: ").strip()

    try:
        if not student:
            raise ValueError("Student name cannot be empty")

        with open(STUDENT_FILE, "a", encoding="utf-8") as file:
            file.write(student + "\n")

    except ValueError as error:
        print("Error:", error)

    else:
        print("Student added successfully.")

# =================================
# VIEW STUDENTS
# =================================

def view_students():
    try:
        with open(STUDENT_FILE, "r", encoding="utf-8") as file:

            students = file.readlines()

            if not students:
                print("No students found.")
                return

            print("\nList of Students:")
            for student in students:
                print(student.strip())

    except FileNotFoundError:
        print("The student records file does not exist.")

# =================================
# SEARCH STUDENT
# =================================

def search_student(name):

    keyword = input("Enter student name to search: ").strip().lower()

    try:

        if not keyword:
            raise ValueError("Search keyword cannot be empty")

        with open(STUDENT_FILE, "r", encoding="utf-8") as file:

            students = file.readlines()

            found = False

            for student in students:
                if student.strip().lower() == keyword:
                    found = True
                    break

            if found:
                print(f"Student '{keyword}' found.")
            else:
                print(f"Student '{keyword}' not found.")

    except FileNotFoundError:
        print("The student records file does not exist.")

# =================================
# COUNT STUDENTS
# =================================

def count_students():
    try:
        with open(STUDENT_FILE, "r", encoding="utf-8") as file:

            students = file.readlines()

            count = len(students)

            print(f"Total number of students: {count}")

    except FileNotFoundError:
        print("The student records file does not exist.")



def main():

    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Count Students")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(name=None)
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student(name=None)
        elif choice == "4":
            count_students()
        elif choice == "5":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":

    main()


# Which mode overwrites existing file contents?
