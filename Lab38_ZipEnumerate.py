# Lab38_ZipEnumerate.py
# Title: Zip and Enumerate
# Purpose: Demonstrate how to use zip() and enumerate() functions in Python.
# Each line is commented to explain the usage of these functions.

# Define two lists for demonstration
names = ["Alice", "Bob", "Charlie"]  # List of names
ages = [25, 30, 35]  # Corresponding list of ages

# Use zip() to combine the two lists into tuples
combined = list(zip(names, ages))  # Pair each name with the corresponding age

# Print the combined list using zip
print("Combined List:", combined)  # Output list of tuples (name, age)

# Use enumerate() to iterate with an index
for index, name in enumerate(names):  # Loop through names with an index
    print(f"Index {index}: {name}")  # Output the index and name from the list