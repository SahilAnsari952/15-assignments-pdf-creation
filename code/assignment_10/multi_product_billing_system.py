"""
Assignment 10: Multi-Product Billing System
Multi-Product Billing System

Problem Statement:
Accept the details (name, quantity, price) of any number of products and
print a properly formatted bill with the grand total.
"""

items = []
grand_total = 0

n = int(input("Enter the number of products: "))

# Accept product details
for i in range(n):
    print(f"\nProduct {i + 1}:")
    name = input("Enter product name: ")
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price per item: "))

    total = qty * price
    grand_total += total
    items.append((name, qty, price, total))

# Generate the final bill
print("\n" + "=" * 52)
print(f"{'Item':<20} {'Qty':>5} {'Price':>12} {'Total':>12}")
print("-" * 52)

for name, qty, price, total in items:
    print(f"{name:<20} {qty:>5} {price:>12.2f} {total:>12.2f}")

print("=" * 52)
print(f"{'Grand Total:':<39} {grand_total:>12.2f}")
print("=" * 52)
