# Lab45_DictionaryMethods.py
# Title: Dictionary Methods
# Purpose: Demonstrate the use of common dictionary methods in Python.
# Each line is commented to explain each method being used.

# Create a dictionary with initial key-value pairs
person = {"name": "Alice", "age": 30, "city": "New York"}  # Initialize dictionary with info

# Get all keys from the dictionary
keys = person.keys()  # Returns a view object of all keys

# Get all values from the dictionary
values = person.values()  # Returns a view object of all values

# Get all items (key-value pairs) from the dictionary
items = person.items()  # Returns a view object of all key-value pairs

# Remove a key-value pair using pop()
removed_value = person.pop("age")  # Remove the 'age' key and get its value

# Print resulting keys, values, and items along with the removed value
print("Keys:", list(keys))      # Convert keys view to list and print
print("Values:", list(values))  # Convert values view to list and print
print("Items:", list(items))    # Convert items view to list and print
print("Removed Value for 'age':", removed_value)  # Output the value that was removed