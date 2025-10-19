# Lab31_Inheritance.py
# Title: Inheritance
# Purpose: Demonstrate how to use inheritance by creating a subclass in Python.
# Each line is commented to explain how inheritance works.

# Define a base class Vehicle
class Vehicle:
    # Initialize the Vehicle with a brand name
    def __init__(self, brand):
        self.brand = brand  # Set the brand for the vehicle

    # Method to display vehicle information
    def info(self):
        print("Vehicle brand is", self.brand)  # Print the vehicle brand

# Define a subclass Car that inherits from Vehicle
class Car(Vehicle):
    # Additional method for Car
    def drive(self):
        print("Driving a", self.brand, "car!")  # Print driving information

# Create an object of the Car class
my_car = Car("Toyota")  # Instantiate Car with brand "Toyota"
my_car.info()   # Call inherited method to display brand info
my_car.drive()  # Call Car-specific method to indicate driving