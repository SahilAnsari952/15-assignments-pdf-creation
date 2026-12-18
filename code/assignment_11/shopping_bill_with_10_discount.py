"""
Assignment 11: Shopping Bill with Discount
Shopping Bill with 10% Discount

Problem Statement:
Accept the customer's name and the details of three products. Calculate the
subtotal, apply a 10% discount if the bill is above ₹2,000 and display the
complete bill.
"""

# Accept customer name
customer_name = input("Enter customer name: ")

# Accept details for Product 1
p1_name = input("\nEnter Product 1 name: ")
p1_qty = int(input(f"Enter quantity of {p1_name}: "))
p1_price = float(input(f"Enter price of {p1_name} (₹): "))

# Accept details for Product 2
p2_name = input("\nEnter Product 2 name: ")
p2_qty = int(input(f"Enter quantity of {p2_name}: "))
p2_price = float(input(f"Enter price of {p2_name} (₹): "))

# Accept details for Product 3
p3_name = input("\nEnter Product 3 name: ")
p3_qty = int(input(f"Enter quantity of {p3_name}: "))
p3_price = float(input(f"Enter price of {p3_name} (₹): "))

# Calculate total price of each product
p1_total = p1_qty * p1_price
p2_total = p2_qty * p2_price
p3_total = p3_qty * p3_price

# Calculate subtotal
subtotal = p1_total + p2_total + p3_total

# Apply 10% discount if total bill is above ₹2,000
if subtotal > 2000:
    discount = subtotal * 0.10
else:
    discount = 0.0

final_bill = subtotal - discount

# Display the complete bill
print("\n" + "=" * 40)
print("            SHOPPING BILL")
print("=" * 40)
print(f"Customer Name : {customer_name}")
print("-" * 40)
print(f"{p1_name} (x{p1_qty} @ ₹{p1_price:.2f}) : ₹{p1_total:.2f}")
print(f"{p2_name} (x{p2_qty} @ ₹{p2_price:.2f}) : ₹{p2_total:.2f}")
print(f"{p3_name} (x{p3_qty} @ ₹{p3_price:.2f}) : ₹{p3_total:.2f}")
print("-" * 40)
print(f"Subtotal             : ₹{subtotal:.2f}")
if discount > 0:
    print(f"Discount (10%)       : -₹{discount:.2f}")
else:
    print("Discount             : Not applicable")
print(f"Final Bill Amount    : ₹{final_bill:.2f}")
print("=" * 40)
