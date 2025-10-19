# Lab22_FunctionReturn.py
# Title: Function with Return Value
# Purpose: Demonstrate how to define a function that returns a value.
# Each line is commented to explain the return process.

# Define a function that calculates the square of a number and returns the result
def square(num):
    # Compute the square of the number
    result = num * num  # Multiply the number by itself
    return result  # Return the computed square

# Call the function and store the returned value in a variable
squared_value = square(7)  # Calculate square of 7 and store the result

# Print the returned value
print("Square of 7 is:", squared_value)  # Output the square value