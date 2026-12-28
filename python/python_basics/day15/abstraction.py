# Abstraction : Abstraction means exposing the essential functionality of an object 
# while hiding unnecessary implementation details.

# Why abstraction

# 1. Hides unnecessary implementation details.
# 2. Makes complex systems easier to use.
# 3. Defines common rules for related classes.
# 4. Encourages consistent interfaces.
# 5. Helps manage large applications.

# Abstract Class: Python provides the abc module to create abstract base classes.
# ABC: Base class for creating abstract classes.
# abstractmethod: Decorator used to declare methods that subclasses must implement.

# Note : that concrete child classes must implement all inherited abstract methods before they can be instantiated.

# from abc import ABC, abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass

# class Dog(Animal):

#     def sound(self):
#         print("Bark")


# class Cat(Animal):

#     def sound(self):
#         print("Meow")


# dog = Dog()
# cat = Cat()

# dog.sound()
# cat.sound()

# ====================

from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def refund(self, amount):
        pass


class UPI(Payment):

    def pay(self, amount):
        print("UPI payment:", amount)

    def refund(self, amount):
        print("UPI refund:", amount)


upi = UPI()

upi.pay(1000)
upi.refund(500)