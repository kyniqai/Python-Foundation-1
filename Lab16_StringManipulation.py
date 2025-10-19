# Lab16_StringManipulation.py
# Title: String Manipulation
# Purpose: Demonstrate common string methods and operations.
# Each line is commented to explain string operations.

# Define an initial string
text = "Hello, Python!"  # Set a greeting message

# Convert string to uppercase
uppercase_text = text.upper()  # Convert all characters in text to uppercase

# Replace a substring in the string
replaced_text = text.replace("Python", "World")  # Replace "Python" with "World" in text

# Split the string into a list of words
words = text.split()  # Split text by whitespace into a list

# Print all the manipulated strings and list of words
print("Original Text:", text)              # Print original text
print("Uppercase Text:", uppercase_text)    # Print uppercase version
print("Replaced Text:", replaced_text)      # Print text after replacement
print("Words List:", words)                 # Print the list of words