# Lab34_ExceptionRaising.py
# Title: Exception Raising
# Purpose: Demonstrate how to manually raise an exception in Python.
# Each line is commented to explain the exception raising mechanism.

# Function that raises an exception if the parameter is negative
def check_positive(num):
    if num < 0:  # Check if num is negative
        # Raise a ValueError with an explanatory message
        raise ValueError("The number must be non-negative!")
    else:
        return "The number is positive or zero"  # Return message if condition is met

# Test the function with a negative number inside try/except block
try:
    result = check_positive(-5)  # Call the function with -5
    print(result)  # Print the result if no exception occurs
except ValueError as err:
    print("Caught an exception:", err)  # Handle and print the error message