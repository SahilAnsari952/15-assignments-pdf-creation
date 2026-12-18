"""
Assignment 15: Cinema Hall Ticket Booking System
Cinema Hall Ticket Booking System

Problem Statement:
Repeatedly show a ticket menu, calculate the ticket price based on the
customer's age, apply a 15% discount for 5 or more tickets, and display the
total collection for the day when the user exits.
"""

total_collection = 0.0

while True:
    # Display the menu of ticket categories
    print("\n--- Cinema Hall Ticket Menu ---")
    print("1. Child (Under 12): ₹120")
    print("2. Adult (12 to 59): ₹200")
    print("3. Senior Citizen (60+): ₹150")
    print("4. Exit & Show Total Collection")

    choice = input("\nEnter '1' to book tickets or '4' to exit: ")

    if choice == "4":
        break
    elif choice != "1":
        print("Invalid choice. Please try again.")
        continue

    # Accept customer age and number of tickets
    age = int(input("Enter customer age: "))
    num_tickets = int(input("Enter number of tickets: "))

    # Calculate ticket price based on age
    if age < 12:
        category = "Child"
        ticket_price = 120
    elif age < 60:
        category = "Adult"
        ticket_price = 200
    else:
        category = "Senior Citizen"
        ticket_price = 150

    subtotal = ticket_price * num_tickets

    # Apply a 15% discount if booking 5 or more tickets
    if num_tickets >= 5:
        discount = subtotal * 0.15
        final_amount = subtotal - discount
        print(f"\nCategory: {category} | Tickets: {num_tickets}")
        print(f"Subtotal: ₹{subtotal:.2f} | 15% Bulk Discount: -₹{discount:.2f}")
    else:
        final_amount = subtotal
        print(f"\nCategory: {category} | Tickets: {num_tickets}")

    print(f"Total Booking Amount: ₹{final_amount:.2f}")

    # Add to overall cinema collection
    total_collection += final_amount

# Display total collection upon exit
print("\n" + "=" * 38)
print(f"Total Collection for the Day: ₹{total_collection:.2f}")
print("=" * 38)
