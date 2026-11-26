# Encapsulation : Encapsulation is the concept of combining data and the methods that operate on that data inside a class,
#  while controlling how that data is accessed or modified.

# Benifits of Encapsulation:

# Helps protect object state from accidental modification.
# Allows validation before changing values.
# Keeps implementation details inside the class.
# Makes code easier to maintain.
# Provides a controlled interface for interacting with data.

# Types of attributes :

# 1. Public attributes : Public attributes can be accessed from outside the class.

class Student:

    def __init__(self, name):
        self.name = name


student = Student("Rahul")

print(student.name)

student.name = "Priya"

print(student.name)

# Protected attributes: A single underscore indicates a protected-by-convention attribute.

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self._salary = salary


employee = Employee("Rahul", 50000)

print(employee._salary)

# _salary indicates that the attribute is intended for internal use or use by subclasses.

# Python does not strictly prevent external access.

# It is a convention, not an access-control mechanism.

# ====== 3. Private Attributes : A double underscore triggers name mangling.
# Python changes the internal attribute name to include the class name, making accidental access or naming conflicts less likely.

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance


account = BankAccount(5000)

print(account._BankAccount__balance)

# Note : Double underscores do not create truly inaccessible private attributes. Python uses name mangling rather than strict privacy.



