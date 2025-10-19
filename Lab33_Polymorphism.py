# Lab33_Polymorphism.py
# Title: Polymorphism
# Purpose: Demonstrate polymorphism where different classes implement a common method.
# Each line is commented to explain how polymorphism is achieved.

# Define a base class with a common method
class Shape:
    def area(self):
        pass  # Placeholder method

# Define a subclass for Rectangle
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width  # Width of the rectangle
        self.height = height  # Height of the rectangle
    
    def area(self):
        return self.width * self.height  # Calculate area of rectangle

# Define a subclass for Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius  # Radius of the circle
    
    def area(self):
        import math
        return math.pi * self.radius * self.radius  # Calculate area of circle

# Create a list of different shape objects
shapes = [Rectangle(2, 3), Circle(5)]  # List containing a Rectangle and a Circle

# Loop through shapes and print the area for each demonstrating polymorphism
for shape in shapes:
    print("Area:", shape.area())  # The correct area method is called based on object type