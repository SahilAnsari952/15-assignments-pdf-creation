"""
Assignment 12: Electricity Consumption Category
Electricity Consumption Category Checker

Problem Statement:
Accept the customer's name and electricity units consumed, classify the
consumption as Low, Medium, High or Very High and show a warning above 500
units.
"""

# Accept customer name and electricity units consumed
customer_name = input("Enter customer name: ")
units = float(input("Enter electricity units consumed: "))

# Evaluate consumption category using if, elif and else
if units < 0:
    print("Error: Invalid input. Electricity units cannot be negative.")
else:
    if units <= 100:
        category = "Low Consumption"
    elif units <= 300:
        category = "Medium Consumption"
    elif units <= 500:
        category = "High Consumption"
    else:
        category = "Very High Consumption"

    print(f"\nCustomer Name  : {customer_name}")
    print(f"Units Consumed : {units}")
    print(f"Category       : {category}")

    if units > 500:
        print("WARNING: Electricity consumption is above 500 units! "
              "Please conserve energy.")
