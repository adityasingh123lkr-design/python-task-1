# Task 1 - Level 10 - Q56: Write a program to handle division by zero using exception handling.

try:
    num = float(input("Enter numerator: "))
    den = float(input("Enter denominator: "))
    result = num / den
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Please enter valid numbers.")
