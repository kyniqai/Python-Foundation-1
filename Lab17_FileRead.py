# Lab17_FileRead.py
# Title: File Read Demonstration
# Purpose: Demonstrate reading from a file using Python.
# Each line is commented to explain file operations.
#
# Note: This code assumes the existence of a file named 'sample.txt' in the same directory.

try:
    # Open the file in read mode
    file = open("sample.txt", "r")  # Open 'sample.txt' to read its contents
    content = file.read()  # Read the entire content of the file into variable 'content'
    print("File Contents:\n", content)  # Print file content
    file.close()  # Properly close the file after reading
except FileNotFoundError:
    # Handle the case where the file does not exist
    print("The file 'sample.txt' was not found.")  # Error message if file is missing