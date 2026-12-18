"""
Assignment 6: Electricity Bill Calculator
Electricity Bill Calculator (Slab Rates)

Problem Statement:
Calculate the electricity bill of multiple customers using slab rates:
Rs.5/unit for the first 100 units, Rs.7/unit for the next 100 units and
Rs.10/unit above 200 units.
"""

class ElectricityBill:
    def __init__(self, customer_name, units_consumed):
        self.customer_name = customer_name
        self.units_consumed = units_consumed

    def calculate_bill(self):
        units = self.units_consumed
        if units <= 100:
            amount = units * 5
        elif units <= 200:
            amount = (100 * 5) + ((units - 100) * 7)
        else:
            # Rate of Rs.10 per unit for usage above 200
            amount = (100 * 5) + (100 * 7) + ((units - 200) * 10)
        return amount

    def print_bill(self):
        total_bill = self.calculate_bill()
        print(f"Customer: {self.customer_name} | "
              f"Units Consumed: {self.units_consumed} | "
              f"Total Bill: ₹{total_bill:.2f}")


# Test with multiple customers
customers = [
    ElectricityBill("Ananya Nair", 85),
    ElectricityBill("Vikram Joshi", 165),
    ElectricityBill("Meera Desai", 250),
]

for bill in customers:
    bill.print_bill()
