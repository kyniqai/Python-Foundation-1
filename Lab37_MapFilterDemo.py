# Lab37_MapFilterDemo.py
# Title: Using Map and Filter
# Purpose: Demonstrate how to use map() and filter() functions in Python.
# Each line is commented to explain how each function transforms a list.

# Define a list of numbers
numbers = [1, 2, 3, 4, 5, 6]  # List of numbers

# Use map() to square each number in the list
squared_numbers = list(map(lambda x: x ** 2, numbers))  # Apply lambda to square numbers

# Use filter() to extract even numbers from the list
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))  # Apply lambda to filter even numbers

# Print the transformed lists
print("Squared Numbers:", squared_numbers)  # Output the list of squares
print("Even Numbers:", even_numbers)        # Output the list of even numbers