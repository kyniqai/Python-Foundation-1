# Lab04_TypeCasting.py
# Title: Type Casting
# Purpose: Demonstrate how to convert between different data types in Python.
# Each line is commented to explain the type casting process.

# Original string that represents a number
num_str = "123"  # A string with numeric content
# Convert string to integer
num_int = int(num_str)  # Convert num_str from a string to an integer
# Convert integer back to string
num_str_again = str(num_int)  # Convert num_int from an integer back to a string
# Convert integer to float
num_float = float(num_int)  # Convert num_int to a floating point number

# Print the results of type casting
print("Original string:", num_str)         # Print the original string
print("Converted to integer:", num_int)     # Print the integer value
print("Converted back to string:", num_str_again)  # Print the string after conversion
print("Converted to float:", num_float)     # Print the float value