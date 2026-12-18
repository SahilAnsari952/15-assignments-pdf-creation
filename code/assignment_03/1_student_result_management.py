"""
Assignment 3: Student Result Management & Shopping Bill
Practical 1: Student Result Management

Problem Statement:
Accept marks of multiple students and display whether each student has
passed or failed. Assume the minimum passing marks are 40.
"""

n = int(input("Enter number of students: "))

for i in range(1, n + 1):
    print(f"\nStudent {i}")
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    if marks >= 40:
        print(f"{name} has Passed.")
    else:
        print(f"{name} has Failed.")
