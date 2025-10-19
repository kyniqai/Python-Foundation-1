# Lab30_ClassDemo.py
# Title: Class Demonstration
# Purpose: Demonstrate how to define a simple class and create objects in Python.
# Each line is commented to explain class definition and object usage.

# Define a class named Person
class Person:
    # Initialize the Person with a name attribute
    def __init__(self, name):
        self.name = name  # Assign the provided name to the instance variable
    
    # Method to display a greeting message
    def greet(self):
        print("Hello, my name is", self.name)  # Print the greeting with the person's name

# Create an object of the Person class
person1 = Person("Alice")  # Instantiate Person with name "Alice"
person1.greet()  # Call the greet method to display a greeting message