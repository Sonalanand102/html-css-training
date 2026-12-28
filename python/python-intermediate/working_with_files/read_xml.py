# XML stands for Extensible Markup Language.
# Python provides a built-in module called xml.etree.ElementTree.

import xml.etree.ElementTree as ET

tree = ET.parse("employees.xml") # Reads and parses an XML file

root = tree.getroot() # Gets the root element

print("Root:", root.tag)

for employee in root.findall("employee"):

    employee_id = employee.get("id")

    name = employee.find("name").text
    department = employee.find("department").text
    salary = employee.find("salary").text

    print("ID:", employee_id)
    print("Name:", name)
    print("Department:", department)
    print("Salary:", salary)

    print("----------------")