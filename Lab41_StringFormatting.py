# Lab41_StringFormatting.py
# Title: String Formatting
# Purpose: Demonstrate different ways to format strings in Python.
# Each line is commented to explain the formatting style used.

# Define some variables for formatting
name = "Alice"  # Name variable
age = 30        # Age variable

# Old-style formatting using the percent operator
old_style = "Name: %s, Age: %d" % (name, age)  # Format the string using % operator

# New-style formatting using str.format()
new_style = "Name: {}, Age: {}".format(name, age)  # Format the string using the format() method

# f-string formatting (available in Python 3.6+)
f_string = f"Name: {name}, Age: {age}"  # Format the string using f-string

# Print all formatted strings
print("Old Style:", old_style)   # Output using old-style formatting
print("New Style:", new_style)   # Output using str.format() method
print("F-String:", f_string)     # Output using f-string