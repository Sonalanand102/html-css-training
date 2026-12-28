# Special methods / Dunder Methods

# Note : Dunder means double underscore.
# Python calls many of these methods automatically in response to operations.

# 1. __init__ : Called during object initialization.

# class Student:

#     def __init__(self, name):
#         self.name = name

# 2. __str__() : Used to define a readable string representation of an object, particularly for str() and print().

# class Student:

#     def __init__(self, name):
#         self.name = name


# student = Student("Rahul")

# print(student)

# class Student:

#     def __init__(self, name):
#         self.name = name

#     def __str__(self):
#         return f"Student Name: {self.name}"


# student = Student("Rahul")

# print(student)

# 3. __repr__() : __repr__() is intended to provide an unambiguous, developer-oriented representation of an object, useful for debugging.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Student(name={self.name!r}, age={self.age!r})"


student = Student("Rahul", 22)

print(repr(student))

# 4. __len__(): Used when we call len() on an object.

class Team:

    def __init__(self, members):
        self.members = members

    def __len__(self):
        return len(self.members)


team = Team(["Rahul", "Priya", "Amit"])

team.__len__()  # len(team)

print(len(team))

# 5. __add__() : Allows us to define what the + operator means for our own objects.

class Number:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)


num1 = Number(10)
num2 = Number(20)


result = num1 + num2

print(result.value)

# __sub__() => (-), __mul__() => (*), __eq__() => (==), __lt__() => (<), __iter__() => Makes an object iterable, __next__() => Defines the next iteration step

class Student:

    school_name = "ABC School"

    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number
        

    @classmethod
    def change_school(cls, new_name):
        cls.school_name = new_name
        return cls.school_name

    

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented

        return self.roll_number == other.roll_number


student1 = Student("Rahul", 101)
student2 = Student("Amit", 101)

student1.name
print(student1.change_school("BCA School"))

student1.__eq__(student2) # student1 == student2
print(student1 == student2)

