"""
Assignment 4: Simple ATM Banking System
Simple ATM Banking System

Problem Statement:
Create a BankAccount class that allows the user to deposit money, withdraw
money and check the balance through an ATM menu.
"""

class BankAccount:
    def __init__(self, account_holder, balance=0.0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited Rs.{amount:.2f}. New Balance: Rs.{self.balance:.2f}")
        else:
            print("Invalid deposit amount. Please enter a positive value.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount. Please enter a positive value.")
        elif amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrew Rs.{amount:.2f}. New Balance: Rs.{self.balance:.2f}")

    def check_balance(self):
        print(f"Account Holder: {self.account_holder}, "
              f"Current Balance: Rs.{self.balance:.2f}")


# Interactive ATM Menu
account = BankAccount("Aarav Sharma", 5000.0)

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        account.check_balance()
    elif choice == "2":
        amount = float(input("Enter amount to deposit: "))
        account.deposit(amount)
    elif choice == "3":
        amount = float(input("Enter amount to withdraw: "))
        account.withdraw(amount)
    elif choice == "4":
        print("Thank you for using the ATM. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
