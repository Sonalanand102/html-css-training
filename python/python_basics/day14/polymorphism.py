# Note: Polymorphism means many forms.
# In OOP, it allows different objects to respond to the same operation or method call in their own way.

# Method overriding: Method overriding happens when a child class provides its own implementation of a method inherited from its parent.

# class Animal:

#     def sound(self):
#         print("Animal makes a sound")


# class Dog(Animal):

#     def sound(self):
#         print("Dog barks")


# class Cat(Animal):

#     def sound(self):
#         print("Cat meows")


# dog = Dog()
# cat = Cat()

# dog.sound()
# cat.sound()


# =====================

# class Dog:

#     def sound(self):
#         print("Bark")


# class Cat:

#     def sound(self):
#         print("Meow")


# class Cow:

#     def sound(self):
#         print("Moo")


# animals = [Dog(), Cat(), Cow()]

# for animal in animals:
#     animal.sound()



# Duck Typing : In Python, the suitability of an object is often determined by the operations it supports, rather than its exact class or inheritance relationship.

# class Dog:

#     def sound(self):
#         print("Bark")


# class Person:

#     def sound(self):
#         print("Hello")


# def make_sound(obj):
#     obj.sound()


# dog = Dog()
# person = Person()

# make_sound(dog)
# make_sound(person)

# Operator overloading : Python also supports polymorphic behaviour through operators.

# print(10 + 20)
# print("Hello " + "Python")
# print([1, 2] + [3, 4])

# overloading vs overriding

# overloading 

# 1. Same method name with different parameter signatures	
# 2. Python does not support traditional signature-based method overloading directly
# 3. Can be approximated with defaults or *args

# overriding

# 1. Child redefines an inherited method
# 2. Child provides its own implementation

class Calculator:

    def __init__(self):
        self.result = 0

    def add(self, *nums):
        for num in nums:
            self.result += num
        return self.result


calculator = Calculator()

print(calculator.add(10, 20))
print(calculator.add(10, 20, 30))







