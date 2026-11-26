# Create a Student class with a private marks attribute. 
# Allow marks to be accessed and updated, 
# but reject values outside the range 0–100.

# Expected behaviour:
# - Create a student with 85 marks.
# - Display the marks.
# - Update marks to 95.
# - Try to update marks to 120.
# - Reject the invalid value.

class Student:

    def __init__(self, name ,marks):
        self.name = name
        self.__marks = marks

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, updated_marks):
        if 0 <= updated_marks <= 100:
            self.__marks = updated_marks
        else:
            raise ValueError("Marks must be between 0 and 100.")


student  = Student("Rahul", 85)

print(student.marks)

student.marks = 95

print(student.marks)

student.marks = 120