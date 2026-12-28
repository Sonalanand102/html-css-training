# JSON stands for JavaScript Object Notation
# It is a lightweight format used to store and exchange structured data. Although its name contains JavaScript, JSON is language-independent and Python supports it through the built-in json module.

# import json

# with open("employees.json", "r", encoding="utf-8") as file:

#     employees = json.load(file)

# for employee in employees:

#     print("Name:", employee["name"])
#     print("Department:", employee["department"])
#     print("Salary:", employee["salary"])

#     print("----------------")

# json.load() reads JSON directly from a file object.
# json.loads() reads JSON from a string.

# import json

# json_string ='''     
#     [
#         {
#             "id": 101,
#             "name": "Rahul",
#             "department": "Engineering",
#             "salary": 50000
#         },
#         {
#             "id": 102,
#             "name": "Priya",
#             "department": "HR",
#             "salary": 45000
#         },
#         {
#             "id": 103,
#             "name": "Amit",
#             "department": "Finance",
#             "salary": 55000
#         }
#     ]
# '''

# employeess = json.loads(json_string)

# for emp in employeess:
#     print("Name:", emp["name"])
#     print("Department:", emp["department"])
#     print("Salary:", emp["salary"])

#     print("----------------")

# import json

# employees = [
#         {
#             "id": 101,
#             "name": "Rahul",
#             "department": "Engineering",
#             "salary": 50000
#         },
#         {
#             "id": 102,
#             "name": "Priya",
#             "department": "HR",
#             "salary": 45000
#         },
#         {
#             "id": 103,
#             "name": "Amit",
#             "department": "Finance",
#             "salary": 55000
#         }
#     ]


# employee = {
#             "id": 101,
#             "name": "Rahul",
#             "department": "Engineering",
#             "salary": 50000
#         }

# with open("output.json", "r", encoding="utf-8") as file:

#     employees = json.load(file)
#     # for i in range(100):
#     #     employee = {
#     #         "id": 101 + i,
#     #         "name": f"Employee_{i + 1}",
#     #         "department": "Department A",
#     #         "salary": 50000 + (i * 1000)
#     #     }

#     #     employees.append(employee)


# json_strng = json.dumps(employees, indent=4)


# print(json_strng)
# print(type(json_strng))

# json.dump(): Python object → JSON file
# json.dumps() : Python object → JSON string
# json.load() : JSON file → Python object
# json.loads() : JSON string → Python object

# import json

# input_id = int(input("Enter employee id:"))
# # name = input("Enter employee name:")
# # department = input("Enter employee department:")
# # salary = input("Enter emplyee salary:")

# # updated_employee = {
# #     "name": name,
# #     "department": department,
# #     "salary": salary
# # }

# with open("output.json", "r", encoding="utf-8") as file:
#     employees = json.load(file)

#     for index, employee in enumerate(employees):
#         if employee["id"] == input_id:
#             print(index)
#             print(employee)
#             employees.pop(index)
#             break
#         else:
#             print("Employee does not exist")



# # new_employee = {
# #     "id" : employees[employees_count - 1]["id"] + 1,
# #     ** new_employee
# # }

# # print(new_employee)
# # employees.append(new_employee)

# with open("output.json", "w", encoding="utf-8") as file:
#     json.dump(employees, file, indent=4)

# print("Employee deleted successfully.")

import json

try:

    with open("employees.json", "r", encoding="utf-8") as file:
        employees = json.load(file)

except FileNotFoundError:
    print("File does not exist!")

except json.JSONDecodeError:
    print("The JSON file contains invalid data!")

else:
    print("JSON loaded successfully!")
    print(employees)