# Lab24_Recursion.py
# Title: Recursion
# Purpose: Demonstrate recursion by calculating the factorial of a number.
# Each line is commented to explain the recursive function process.

# Define a recursive function to calculate factorial
def factorial(n):
    # Base case: if n is 0, return 1
    if n == 0:
        return 1  # 0! is defined as 1
    # Recursive case: call factorial with n-1
    return n * factorial(n - 1)  # Multiply n by factorial of n-1

# Calculate the factorial of 5 using recursion
fact_5 = factorial(5)  # Compute factorial of 5

# Print the computed factorial
print("Factorial of 5 is:", fact_5)  # Output should be 120