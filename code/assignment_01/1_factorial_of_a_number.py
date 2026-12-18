"""
Assignment 1: Basic Python Programs
Program 1: Factorial of a Number

Problem Statement:
Accept a number from the user and display its factorial.
"""

# Factorial Programme
def factorial():
    n = int(input("Enter a number: "))

    if n < 0:
        print("Factorial is not defined for negative numbers.")
        return

    f = 1
    for i in range(1, n + 1):
        f = f * i

    print("Factorial =", f)


factorial()
