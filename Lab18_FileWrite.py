# Lab18_FileWrite.py
# Title: File Write Demonstration
# Purpose: Demonstrate writing to a file using Python.
# Each line is commented to explain file operations.

# Define some content to write into the file
content = "Hello, file writing in Python!"  # The text that will be written to the file

# Open a file in write mode (this will create the file if it does not exist)
with open("output.txt", "w") as file:  # Open 'output.txt' for writing; automatically closes when done
    file.write(content)  # Write the content into the file

# Inform the user that the writing operation is complete
print("Content written to output.txt")  # Output message to confirm writing