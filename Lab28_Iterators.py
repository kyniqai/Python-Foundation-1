# Lab28_Iterators.py
# Title: Iterators
# Purpose: Demonstrate the use of iterators to manually iterate over a collection.
# Each line is commented to explain iterator creation and usage.

# Create a list of sample elements
elements = ["a", "b", "c", "d"]  # Define a list of characters

# Create an iterator for the list using iter()
iterator = iter(elements)  # Get an iterator for the list

# Loop manually through the iterator using next()
try:
    while True:
        element = next(iterator)  # Get the next element from the iterator
        print("Iterated element:", element)  # Print the current element
except StopIteration:
    # When no more items are available, StopIteration is raised
    pass  # End of iteration