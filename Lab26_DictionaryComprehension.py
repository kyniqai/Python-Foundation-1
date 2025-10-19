# Lab26_DictionaryComprehension.py
# Title: Dictionary Comprehension
# Purpose: Demonstrate how to create dictionaries using comprehensions in Python.
# Each line is commented to explain the dictionary comprehension process.

# Create a dictionary where the keys are numbers and the values are their cubes
cubed_dict = {x: x ** 3 for x in range(6)}  # Dictionary comprehension: key x and value x^3 for x in 0...5

# Print the resulting dictionary
print("Dictionary of cubes:", cubed_dict)  # Output the dictionary with cubes