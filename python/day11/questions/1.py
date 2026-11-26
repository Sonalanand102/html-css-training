# create an Employee class containing:
# - Name
# - Employee ID
# - Salary
# - A method to display employee details.
# Create three employee objects with different information.

class Employee:

    def add_employee_details(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary


emp1 = Employee()
emp2 = Employee()
emp3 = Employee()

emp1.add_employee_details("Rahul", 101, 30000)
emp2.add_employee_details("Sonal", 102, 40000)
emp3.add_employee_details("Chandni", 103, 50000)

print(emp1.name, emp1.emp_id, emp1.salary)
print(emp2.name, emp2.emp_id, emp2.salary)
print(emp3.name, emp3.emp_id, emp3.salary)


