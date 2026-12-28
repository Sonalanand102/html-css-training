# CSV stands for Comma-Separated Values.

import csv # built-in module in Python to work with CSV files

with open("employees.csv", "r", newline="", encoding="utf-8") as file:

 
    reader = csv.DictReader(file) # creates a CSV reader.
    # reader(), DictReader()
    header = next(reader) # Read the header row.

    # next() : it retrieves the next item from an iterator.
    employee_name = []
    for row in reader: # Each row is a list.
        employee_name.append(row["name"])
        print("Employee Name:", row["name"])

    print("Employee Names:", employee_name)

# Python's csv module has its own mechanism to handle these line endings.

# import csv

# employees = [
#     [101, "Rahul", "Engineering", 50000],
#     [102, "Priya", "HR", 45000],
#     [103, "Amit", "Finance", 55000]
# ]

# with open("new_employees.csv", "w", newline="", encoding="utf-8") as file:

#     writer = csv.writer(file)

#     writer.writerow(["id", "name", "department", "salary"])

#     writer.writerows(employees)

# print("CSV file created successfully!")

import csv

new_employee = [105, "Neha", "Marketing", 48000]

with open("employees.csv", "a", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(new_employee)

# newline="" is recommended when opening CSV files to avoid extra blank lines on some platforms.

# import csv

# employees = [
#     {
#         "id": 101,
#         "name": "Rahul",
#         "department": "Engineering",
#         "salary": 50000
#     },
#     {
#         "id": 102,
#         "name": "Priya",
#         "department": "HR",
#         "salary": 45000
#     }
# ]

# fieldnames = ["id", "name", "department", "salary"]

# with open("employees_dict.csv", "w", newline="", encoding="utf-8") as file:

#     writer = csv.DictWriter(file, fieldnames=fieldnames)

#     writer.writeheader()

#     writer.writerows(employees)