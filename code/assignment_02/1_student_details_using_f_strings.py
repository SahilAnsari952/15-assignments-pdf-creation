"""
Assignment 2: Student Details & Simple Calculator
Program 1: Student Details using f-strings

Problem Statement:
Write a Python program to accept student details and display them using
f-strings.
"""

name = input("Enter student name: ")
roll_no = int(input("Enter roll number: "))
age = int(input("Enter age: "))
course = input("Enter course: ")
percentage = float(input("Enter percentage: "))

print("\n------ STUDENT DETAILS ------")
print(f"Name        : {name}")
print(f"Roll Number : {roll_no}")
print(f"Age         : {age}")
print(f"Course      : {course}")
print(f"Percentage  : {percentage:.2f}%")
