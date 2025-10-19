# Lab40_TupleUnpacking.py
# Title: Tuple Unpacking
# Purpose: Demonstrate how to unpack values from a tuple into separate variables.
# Each line is commented to explain the unpacking process.

# Define a tuple with three elements
data = ("Alice", 28, "Engineer")  # Tuple representing (name, age, profession)

# Unpack the tuple into individual variables
name, age, profession = data  # Each variable receives a corresponding value from the tuple

# Print the unpacked variables
print("Name:", name)           # Output the name
print("Age:", age)             # Output the age
print("Profession:", profession)  # Output the profession