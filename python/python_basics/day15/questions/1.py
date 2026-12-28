# Create an abstract class called Shape 
# that defines an abstract method area().
#  Create child classes Rectangle and Circle 
# that implement their own area calculations.

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):

    def area(self, length, breadth):
        print(f"Area of Reatangle is {(length * breadth)}.")

class Circle(Shape):

    def area(self, radius):
        print(f"Area of Circle is {3.14 * radius * radius}.")


circle = Circle()
reactangle = Rectangle()

circle.area(2)
reactangle.area(2, 4)
