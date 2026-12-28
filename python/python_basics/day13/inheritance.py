# inheritance : Inheritance is an OOP concept where one class can acquire and reuse attributes and methods from another class.

# Parent class/ Base Class: The class whose functionality is inherited.

# Child class/ Derived class: The class that inherits functionality.

# Single inheritance : One child class inherits from one parent class.

# class Animal:

#     def eat(self):
#         print("Animal is eating.")

# class Dog(Animal):

#     def bark(self):
#         print("Dog is barking.")


# dog = Dog()

# dog.eat()
# dog.bark()

# 2. Multilevel inheritance : A class inherits from a child class, forming a chain.

# class Animal:

#     def eat(self):
#         print("Eating")


# class Dog(Animal):

#     def bark(self):
#         print("Barking")


# class Puppy(Dog):

#     def weep(self):
#         print("Weeping")


# puppy = Puppy()

# puppy.eat()
# puppy.bark()
# puppy.weep()

# Multiple Inheritance : One child class inherits from multiple parent classes.

# class Father:

#     def skills(self):
#         print("Gardening")


# class Mother:

#     def talent(self):
#         print("Cooking")


# class Child(Father, Mother):

#     def hobby(self):
#         print("Playing")


# child = Child()

# child.skills()
# child.talent()
# child.hobby()

# Hierarchical inheritance : Multiple child classes inherit from one parent class.

class Animal:

    def eat(self):
        print("Eating")


class Dog(Animal):

    def bark(self):
        print("Barking")


class Cat(Animal):

    def meow(self):
        print("Meowing")


dog = Dog()
cat = Cat()

dog.eat()
dog.bark()

cat.eat()
cat.meow()

# =========== Hybrid inheritance : Hybrid inheritance is a combination of two or more inheritance types.


