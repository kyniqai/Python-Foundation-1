# Lab25_ListComprehension.py
# Title: List Comprehension
# Purpose: Demonstrate the use of list comprehensions to create lists efficiently.
# Each line is commented to explain each step.

# Create a list of squares for numbers 0 through 9 using list comprehension
squares = [x * x for x in range(10)]  # Loop through numbers and compute their square

# Print the resulting list of squares
print("List of squares from 0 to 9:", squares)  # Output the computed list