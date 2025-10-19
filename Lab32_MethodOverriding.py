# Lab32_MethodOverriding.py
# Title: Method Overriding
# Purpose: Demonstrate how to override methods in a subclass.
# Each line is commented to explain the overriding process.

# Base class with a method
class Animal:
    def sound(self):
        print("Some generic sound")  # Generic sound method

# Derived class that overrides the sound method
class Dog(Animal):
    def sound(self):
        print("Bark!")  # Specific sound for Dog

# Create objects of both the base and derived classes
generic_animal = Animal()  # Instance of Animal
generic_animal.sound()     # Calls Animal's sound method

dog = Dog()  # Instance of Dog
dog.sound()  # Calls overridden sound method in Dog