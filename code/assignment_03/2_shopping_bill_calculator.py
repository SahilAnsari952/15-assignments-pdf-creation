"""
Assignment 3: Student Result Management & Shopping Bill
Practical 2: Shopping Bill Calculator

Problem Statement:
Accept product details, quantity and price. Calculate the total bill.
"""

product = input("Enter product name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per item: "))

total = quantity * price

print("\n------ SHOPPING BILL ------")
print(f"Product        : {product}")
print(f"Quantity       : {quantity}")
print(f"Price per item : Rs. {price:.2f}")
print(f"Total Amount   : Rs. {total:.2f}")
