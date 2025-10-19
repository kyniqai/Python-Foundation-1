# Lab27_Generators.py
# Title: Generators
# Purpose: Demonstrate how to define and use a generator function in Python.
# Each line is commented to explain generator creation and iteration.

# Define a generator function that yields even numbers
def generate_evens(limit):
    # Iterate through numbers from 0 to limit (exclusive)
    for num in range(limit):
        # Check if the number is even
        if num % 2 == 0:
            yield num  # Yield the number if it is even

# Use the generator and print each even number
for even in generate_evens(10):  # Iterate over even numbers from 0 up to 10
    print("Even number:", even)  # Output each even number yielded by the generator