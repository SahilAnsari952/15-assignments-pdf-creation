"""
Assignment 1: Basic Python Programs
Program 3: Even or Odd (using Bitwise AND)

Problem Statement:
Accept a number and check whether it is even or odd.
"""

num = int(input("Enter a number: "))

if num & 1 == 0:
    print("Even")
else:
    print("Odd")
