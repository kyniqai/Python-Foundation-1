# Lab42_DateTimeModule.py
# Title: Date and Time Module
# Purpose: Demonstrate how to work with date and time using the datetime module in Python.
# Each line is commented to explain the datetime operations.

# Import the datetime module to work with dates and times
import datetime  # Import the datetime module

# Get the current date and time
now = datetime.datetime.now()  # Get current local date and time

# Format the current date and time in a readable format
formatted_now = now.strftime("%Y-%m-%d %H:%M:%S")  # Format date and time as string

# Print the formatted date and time
print("Current Date and Time:", formatted_now)  # Output the formatted current date and time