"""
Assignment 2: Student Details & Simple Calculator
Program 2: Simple Calculator

Problem Statement:
Accept two numbers and perform arithmetic operations.
"""

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\n--- CALCULATOR ---")
print(f"Addition       : {num1 + num2}")
print(f"Subtraction    : {num1 - num2}")
print(f"Multiplication : {num1 * num2}")

if num2 != 0:
    print(f"Division       : {num1 / num2:.2f}")
    print(f"Floor Division : {num1 // num2}")
    print(f"Remainder      : {num1 % num2}")
else:
    print("Division is not possible (cannot divide by zero).")
