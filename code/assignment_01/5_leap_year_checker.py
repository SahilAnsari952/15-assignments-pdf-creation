"""
Assignment 1: Basic Python Programs
Program 5: Leap Year Checker

Problem Statement:
Accept a year and check whether it is a leap year.
"""

# Leap Year Checker
import calendar

year = int(input("Enter a year: "))

if calendar.isleap(year):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
