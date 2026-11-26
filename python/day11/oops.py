# OOPS : Object-Oriented Programming is a programming paradigm in which we organize software around objects that combine data and the operations that work on that data.

# class : A class is a blueprint or template used to create objects. It defines what data an object can contain and what actions it can perform.

# Noye :Use PascalCase for class names, such as StudentDetails and BankAccount.

# class ClassName:
    # Attributes
    # Methods

class Student:

    def display(self):
        print("Student details")

# Objects : An object is an instance of a class. We use the class blueprint to create actual objects.

class Student:

    def display(self):
        print("Welcome to Python")

student1 = Student()
student2 = Student()
student3 = Student()

student1.display()
student2.display()
student3.display()

# Attributes : Attributes are variables associated with a class or an object.
# Instance(Objects) Attribute :These belong to individual objects.
# 

class Student:
    def __set_details__(self):
        print("called")


student1 = Student()
# student1.set_details("Rahul", 22)

student2 = Student()
# student2.set_details("Priya", 21)

# print(student1.name)
# print(student2.name) 

# Class attributes : These are shared through the class and available to its instances unless shadowed by an instance attribute.

class Student:

    college = "ABC College"

    def display(self):
        print(self.college)


student1 = Student()
student2 = Student()

print(student1.college)
print(student2.college)
print(Student.college)

# Methods : methods are functions defined inside a class.

# Instance methods: Work with a particular object's state and conventionally take self.
# Class methods: Work with class-level state and use @classmethod with cls.
# Static methods: Utility functions grouped inside a class, generally using @staticmethod.

class Student:

    college = "ABC College"

    def display(self):
        print("Student method")

    @classmethod
    def college_name(cls):
        print(cls.college)

    @staticmethod
    def welcome():
        print("Welcome students")


student = Student()

student.display()
Student.college_name()
Student.welcome()