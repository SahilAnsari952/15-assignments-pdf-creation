"""
Assignment 14: Password Strength Checker
Password Strength Checker

Problem Statement:
Accept a password and classify it as Weak, Medium or Strong based on its
length and whether it contains a digit. Also display whether it contains at
least one uppercase letter.
"""

# Accept a password from the user
password = input("Enter your password: ")

has_digit = False
has_upper = False

# Loop through each character to check for digits and uppercase letters
for char in password:
    if char.isdigit():
        has_digit = True
    elif char.isupper():
        has_upper = True

# Evaluate the password based on length and character conditions
if len(password) < 8:
    print("Weak Password")
elif not has_digit:
    print("Medium Password")
else:
    print("Strong Password")

# Display uppercase check status
if has_upper:
    print("Contains at least one uppercase letter.")
else:
    print("Does not contain an uppercase letter.")
