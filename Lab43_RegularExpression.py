# Lab43_RegularExpression.py
# Title: Regular Expressions
# Purpose: Demonstrate how to use the re module for pattern matching in Python.
# Each line is commented to explain the usage of regular expressions.

# Import the re module for regex operations
import re  # Import regex module

# Define a sample text to search within
text = "My phone number is 123-456-7890."  # Sample text containing a phone number

# Define a regex pattern to capture a phone number pattern
pattern = r"\d{3}-\d{3}-\d{4}"  # Pattern for a phone number in format xxx-xxx-xxxx

# Use re.search() to find the first match of the pattern
match = re.search(pattern, text)  # Search for the phone number pattern in the text

# Check if the pattern was found and print the match
if match:  # If a match is found
    print("Found phone number:", match.group())  # Output the matched phone number
else:
    print("No phone number found")  # Inform if no match is found