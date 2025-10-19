# Lab23_LambdaFunctions.py
# Title: Lambda Functions
# Purpose: Demonstrate how to define and use lambda (anonymous) functions in Python.
# Each line is commented to explain the lambda function definition and usage.

# Define a lambda function that adds two numbers
add = lambda x, y: x + y  # Create a lambda that takes x and y then returns their sum

# Call the lambda function with arguments and store the result
result = add(5, 3)  # Call add with 5 and 3

# Print the result of the lambda function
print("Result of lambda add:", result)  # Output should be 8