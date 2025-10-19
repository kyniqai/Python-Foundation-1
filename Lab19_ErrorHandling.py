# Lab19_ErrorHandling.py
# Title: Error Handling with Try/Except
# Purpose: Demonstrate how to use try/except blocks to handle errors.
# Each line is commented to explain the error handling mechanism.

# Attempt to convert a non-numeric string to an integer and handle potential errors
try:
    number = int("not_a_number")  # Try converting a non-numeric string to an integer
except ValueError as e:  # Catch a ValueError if conversion fails
    print("Error occurred:", e)  # Print the error message