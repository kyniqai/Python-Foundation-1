# Lab15_SetDemo.py
# Title: Set Demonstration
# Purpose: Demonstrate how to use sets for unique collection operations.
# Each line is commented to explain set operations.

# Create a set of numbers
unique_numbers = {1, 2, 3, 2, 1}  # Define a set; duplicates will be removed automatically

# Add a new element to the set
unique_numbers.add(4)  # Add number 4 to the set

# Remove an element from the set (if it exists)
unique_numbers.discard(2)  # Remove the number 2 from the set

# Iterate over the set and print each unique number
for number in unique_numbers:  # Loop through each element in the set
    print("Unique Number:", number)  # Print the number