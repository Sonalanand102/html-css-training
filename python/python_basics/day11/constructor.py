# constructor : A constructor is a special method that Python calls automatically when an object is created. 
# It is commonly used to initialize an object's attributes.

# Self : self refers to the current instance of the class. 
# It allows us to access and modify the attributes and methods belonging to that particular object.

# class Student:

#     def __init__(self):
#         print("Student object created.")


# student1 = Student()
# student2 = Student()

#  -------------------------------
# class Student:

#     def __init__(self, name, age, course):
#         self.name = name
#         self.age = age
#         self.course = course

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Course:", self.course)

#     @staticmethod
#     def update_student(data):
#         print(data)


# student1 = Student("Rahul", 22, "Python")
# student2 = Student("Priya", 21, "Java")
# student3 = Student("Krishna", 21, "HTML")

# student1.display()
# student2.display()

# student1.update_student({
#     "name" : "rahul",
#     "age" : 22,
#     "course" : "HTML"
# })

# ==============================

class Employee:

    def __init__(self, name, department="IT"):
        self.name = name
        self.department = department

    def display(self):
        print(self.name, self.department)


employee1 = Employee("Rahul")
employee2 = Employee("Priya", "HR")

employee1.display()
employee2.display()
