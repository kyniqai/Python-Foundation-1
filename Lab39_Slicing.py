# Lab39_Slicing.py
# Title: Slicing
# Purpose: Demonstrate how to slice lists and strings in Python.
# Each line is commented to explain the slicing operation.

# Define a list to demonstrate slicing
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]  # List from 0 to 9

# Slice a sublist from index 2 to 5 (5 not included)
sublist = numbers[2:5]  # Extract elements at positions 2,3,4

# Define a string to demonstrate slicing
text = "PythonSlicing"  # A sample string

# Slice a substring from the string (first 6 characters)
substring = text[:6]  # Extract first 6 characters

# Print the slices
print("Sublist (index 2 to 4):", sublist)  # Output the sliced list
print("Substring (first 6 chars):", substring)  # Output the sliced substring