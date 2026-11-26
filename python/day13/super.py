# super() : super() allows us to access methods from the next class in the MRO.
#  It is particularly useful for extending parent initialization.

# class Person:

#     def __init__(self, name):
#         self.name = name


# class Employee(Person):

#     def __init__(self, name, salary):
#         super().__init__(name)
#         self.salary = salary

#     def display(self):
#         print("Name:", self.name)
#         print("Salary:", self.salary)


# employee = Employee("Rahul", 50000)

# employee.display()

# print(Employee.mro())

class Employee:

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display_details(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)


class Developer(Employee):

    def __init__(self, name, employee_id, language):
        super().__init__(name, employee_id)
        self.language = language

    def display(self):
        self.display_details()
        print("Programming Language:", self.language)


class Designer(Employee):

    def __init__(self, name, employee_id, tool):
        super().__init__(name, employee_id)
        self.tool = tool

    def display(self):
        self.display_details()
        print("Design Tool:", self.tool)


developer = Developer("Rahul", 101, "Python")
designer = Designer("Priya", 102, "Figma")

developer.display()
designer.display()