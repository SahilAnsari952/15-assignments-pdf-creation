"""Content for all 15 Python assignments: code, sample inputs and explanations."""

ASSIGNMENTS = [
# ---------------------------------------------------------------- 1
{
 "no": 1,
 "title": "Basic Python Programs",
 "concepts": ["Functions", "for loop", "if-elif-else", "Operators (incl. bitwise &)", "Modules (calendar)", "Exceptions"],
 "programs": [
  {
   "name": "Program 1: Factorial of a Number",
   "problem": "Accept a number from the user and display its factorial.",
   "inputs": ["5"],
   "code": '''# Factorial Programme
def factorial():
    n = int(input("Enter a number: "))

    if n < 0:
        print("Factorial is not defined for negative numbers.")
        return

    f = 1
    for i in range(1, n + 1):
        f = f * i

    print("Factorial =", f)


factorial()''',
   "explain": [
     "The program takes a whole number <code>n</code> as input from the user.",
     "If the number is negative, it prints a message, because factorial is not defined for negative numbers.",
     "Otherwise, a <code>for</code> loop multiplies all numbers from 1 to <code>n</code> into <code>f</code>, and the final product is displayed as the factorial (5! = 1 × 2 × 3 × 4 × 5 = 120).",
   ],
  },
  {
   "name": "Program 2: Prime Number Check",
   "problem": "Write a function that checks whether a given number is prime.",
   "inputs": [],
   "code": '''def is_prime_quick(n):
    if n <= 1:
        return False
    return all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))


print("Is 15 prime?", is_prime_quick(15))
print("Is 17 prime?", is_prime_quick(17))''',
   "explain": [
     "The function first checks whether <code>n</code> is less than or equal to 1 and returns <code>False</code>, because such numbers are not prime.",
     "It then checks divisibility of <code>n</code> by every number from 2 up to the square root of <code>n</code>.",
     "<code>all()</code> returns <code>True</code> only if no divisor is found, so the number is prime; otherwise it returns <code>False</code> (15 is divisible by 3, while 17 has no divisors).",
   ],
  },
  {
   "name": "Program 3: Even or Odd (using Bitwise AND)",
   "problem": "Accept a number and check whether it is even or odd.",
   "inputs": ["7"],
   "code": '''num = int(input("Enter a number: "))

if num & 1 == 0:
    print("Even")
else:
    print("Odd")''',
   "explain": [
     "The program takes an integer as input from the user.",
     "It uses the bitwise AND operator (<code>num &amp; 1</code>) to look at the last binary bit of the number. Even numbers always end with bit 0 and odd numbers with bit 1.",
     "If the result is 0, it prints \"Even\"; otherwise, it prints \"Odd\".",
   ],
  },
  {
   "name": "Program 4: Temperature Conversion",
   "problem": "Accept a temperature and its scale (C, F or K) and convert it into Celsius.",
   "inputs": ["100", "F"],
   "code": '''# Temperature Conversion Programme
def convert_to_celsius(value, from_scale):
    from_scale = from_scale.upper()

    if from_scale == "C":
        return value
    elif from_scale == "F":
        return (value - 32) * 5 / 9
    elif from_scale == "K":
        return value - 273.15
    else:
        raise ValueError("Galat scale. Use C, F, or K.")


value = float(input("Enter temperature: "))
scale = input("Enter scale (C, F, K): ")

result = convert_to_celsius(value, scale)
print(f"Temperature in Celsius: {result:.2f}")''',
   "explain": [
     "The program takes the temperature and its scale (C, F or K) as user input.",
     "The function <code>convert_to_celsius()</code> uses if-elif-else to apply the correct formula: F → C uses (F − 32) × 5/9 and K → C uses K − 273.15.",
     "It displays the converted temperature in Celsius rounded to two decimal places; if an invalid scale is entered, it raises a <code>ValueError</code>.",
   ],
  },
  {
   "name": "Program 5: Leap Year Checker",
   "problem": "Accept a year and check whether it is a leap year.",
   "inputs": ["1999"],
   "code": '''# Leap Year Checker
import calendar

year = int(input("Enter a year: "))

if calendar.isleap(year):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")''',
   "explain": [
     "The program imports Python's built-in <code>calendar</code> module and takes a year as user input.",
     "It uses <code>calendar.isleap()</code> to check whether the year is a leap year (divisible by 4, but not by 100 unless also divisible by 400).",
     "If the function returns <code>True</code>, it prints that the year is a leap year; otherwise, it prints that it is not.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 2
{
 "no": 2,
 "title": "Student Details & Simple Calculator",
 "concepts": ["input()", "Type conversion (int, float)", "f-strings", "Arithmetic operators", "if-else"],
 "programs": [
  {
   "name": "Program 1: Student Details using f-strings",
   "problem": "Write a Python program to accept student details and display them using f-strings.",
   "inputs": ["Risa", "164", "19", "CSE AI", "100"],
   "code": '''name = input("Enter student name: ")
roll_no = int(input("Enter roll number: "))
age = int(input("Enter age: "))
course = input("Enter course: ")
percentage = float(input("Enter percentage: "))

print("\\n------ STUDENT DETAILS ------")
print(f"Name        : {name}")
print(f"Roll Number : {roll_no}")
print(f"Age         : {age}")
print(f"Course      : {course}")
print(f"Percentage  : {percentage:.2f}%")''',
   "explain": [
     "You enter the student's name, roll number, age, course and percentage.",
     "The program stores the details and converts the number inputs into the correct format using <code>int()</code> and <code>float()</code>.",
     "Then it displays all the details using f-strings, with the percentage shown to two decimal places (<code>:.2f</code>).",
   ],
  },
  {
   "name": "Program 2: Simple Calculator",
   "problem": "Accept two numbers and perform arithmetic operations.",
   "inputs": ["2", "45"],
   "code": '''num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\\n--- CALCULATOR ---")
print(f"Addition       : {num1 + num2}")
print(f"Subtraction    : {num1 - num2}")
print(f"Multiplication : {num1 * num2}")

if num2 != 0:
    print(f"Division       : {num1 / num2:.2f}")
    print(f"Floor Division : {num1 // num2}")
    print(f"Remainder      : {num1 % num2}")
else:
    print("Division is not possible (cannot divide by zero).")''',
   "explain": [
     "The user enters two numbers, which are converted to <code>float</code>.",
     "The program calculates their sum, difference and product using the <code>+</code>, <code>-</code> and <code>*</code> operators.",
     "If the second number is not zero, it also calculates division, floor division (<code>//</code>) and remainder (<code>%</code>); otherwise, it says division is not possible.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 3
{
 "no": 3,
 "title": "Student Result Management & Shopping Bill",
 "concepts": ["for loop", "range()", "if-else", "input()", "f-strings with formatting"],
 "programs": [
  {
   "name": "Practical 1: Student Result Management",
   "problem": "Accept marks of multiple students and display whether each student has passed or failed. Assume the minimum passing marks are 40.",
   "inputs": ["3", "Risa", "85", "Adarsh", "72", "Karan", "35"],
   "code": '''n = int(input("Enter number of students: "))

for i in range(1, n + 1):
    print(f"\\nStudent {i}")
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    if marks >= 40:
        print(f"{name} has Passed.")
    else:
        print(f"{name} has Failed.")''',
   "explain": [
     "First, we take the number of students as input and use a <code>for</code> loop to repeat the process for each student.",
     "Then, we accept each student's name and marks using <code>input()</code>.",
     "Using if-else, we check whether the marks are 40 or above to display \"Passed\", otherwise \"Failed\".",
   ],
  },
  {
   "name": "Practical 2: Shopping Bill Calculator",
   "problem": "Accept product details, quantity and price. Calculate the total bill.",
   "inputs": ["Notebook", "5000", "20"],
   "code": '''product = input("Enter product name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per item: "))

total = quantity * price

print("\\n------ SHOPPING BILL ------")
print(f"Product        : {product}")
print(f"Quantity       : {quantity}")
print(f"Price per item : Rs. {price:.2f}")
print(f"Total Amount   : Rs. {total:.2f}")''',
   "explain": [
     "First, we accept the product name, quantity and price per item from the user.",
     "Then, we multiply the quantity by the price to calculate the total bill amount.",
     "Finally, we display the product details and total amount using f-strings inside <code>print()</code>.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 4
{
 "no": 4,
 "title": "Simple ATM Banking System",
 "concepts": ["Classes & objects", "Variables", "if-elif-else", "Functions (methods)", "while loop"],
 "programs": [
  {
   "name": "Simple ATM Banking System",
   "problem": "Create a BankAccount class that allows the user to deposit money, withdraw money and check the balance through an ATM menu.",
   "inputs": ["1", "2", "1500", "3", "2000", "3", "10000", "5", "4"],
   "code": '''class BankAccount:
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
    print("\\n===== ATM MENU =====")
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
        print("Invalid choice. Please try again.")''',
   "explain": [
     "First, we create a <code>BankAccount</code> class and initialize the account holder's name and balance using <code>__init__()</code>.",
     "Then, we define methods for depositing money, withdrawing money and checking the current balance with proper conditions: a deposit must be positive, and a withdrawal must be positive and not more than the balance (otherwise \"Insufficient funds\" is shown).",
     "Finally, we create a bank account object and use a <code>while</code> loop to show an ATM menu again and again, so the user can check balance, deposit or withdraw until they choose Exit (<code>break</code>).",
   ],
   "note": "Improvement over the earlier version: the old <code>withdraw()</code> had its conditions reversed, so a valid withdrawal of Rs.2000 was rejected. The conditions are now in the right order, and the <code>while</code> loop listed in the concepts has been added as an ATM menu.",
  },
 ],
},
# ---------------------------------------------------------------- 5
{
 "no": 5,
 "title": "Student Grade & Report Card Calculator",
 "concepts": ["Data types (list, str, int, float)", "for loop", "Functions (methods)", "Conditionals", "Classes & objects"],
 "programs": [
  {
   "name": "Student Grade & Report Card Calculator",
   "problem": "Store the marks of several students, calculate each student's average and grade, and display a report card for each.",
   "inputs": [],
   "code": '''class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks          # list of integers

    def calculate_average(self):
        total = 0
        for mark in self.marks:
            total += mark
        return total / len(self.marks)

    def get_grade(self):
        avg = self.calculate_average()
        # Return a simple grade based on average
        if avg >= 80:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "Fail"

    def display_report(self):
        avg = self.calculate_average()
        grade = self.get_grade()
        print("-" * 35)
        print(f"Student Name  : {self.name}")
        print(f"Marks         : {self.marks}")
        print(f"Average Marks : {avg:.2f}")
        print(f"Grade         : {grade}")


# Create Student objects and loop through them
student1 = Student("Risa", [95, 90, 98])
student2 = Student("Karan", [65, 65, 72])
student3 = Student("Harsh", [45, 50, 55])

students = [student1, student2, student3]

for student in students:
    student.display_report()
print("-" * 35)''',
   "explain": [
     "First, we create a <code>Student</code> class to store the student's name and marks (a list) using <code>__init__()</code>.",
     "Then, we calculate the average marks using a <code>for</code> loop and assign grades using if-elif-else conditions (A ≥ 80, B ≥ 60, C ≥ 50, otherwise Fail).",
     "Finally, we create student objects, store them in a list and use a loop to display each student's report with their marks, average and grade.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 6
{
 "no": 6,
 "title": "Electricity Bill Calculator",
 "concepts": ["Classes & objects", "if-elif-else", "Methods", "Lists", "for loop"],
 "programs": [
  {
   "name": "Electricity Bill Calculator (Slab Rates)",
   "problem": "Calculate the electricity bill of multiple customers using slab rates: Rs.5/unit for the first 100 units, Rs.7/unit for the next 100 units and Rs.10/unit above 200 units.",
   "inputs": [],
   "code": '''class ElectricityBill:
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
    bill.print_bill()''',
   "explain": [
     "First, we create an <code>ElectricityBill</code> class to store the customer's name and units consumed using <code>__init__()</code>.",
     "Then, we calculate the electricity bill using if-elif-else conditions based on different unit rates (slabs). For example, 165 units = 100 × 5 + 65 × 7 = ₹955.",
     "Finally, we create multiple customer objects, store them in a list and use a <code>for</code> loop to calculate and display each customer's total bill.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 7
{
 "no": 7,
 "title": "Library Book Management",
 "concepts": ["Classes & objects", "Boolean attributes", "if-else", "Lists of objects", "for loop"],
 "programs": [
  {
   "name": "Library Book Borrow & Return System",
   "problem": "Create a Book class that keeps track of whether a book is available, and allows books to be borrowed and returned.",
   "inputs": [],
   "code": '''class Book:
    def __init__(self, title, author, is_available=True):
        self.title = title
        self.author = author
        self.is_available = is_available

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            print(f"You have borrowed '{self.title}' by {self.author}.")
        else:
            print(f"Sorry, '{self.title}' is already borrowed.")

    def return_book(self):
        if not self.is_available:
            self.is_available = True
            print(f"Thank you for returning '{self.title}'.")
        else:
            print(f"'{self.title}' was not borrowed.")


# Create a list of books
library = [
    Book("Python Crash Course", "Eric Matthes"),
    Book("Clean Code", "Robert C. Martin"),
    Book("Automate the Boring Stuff", "Al Sweigart"),
]

print("Available Books:")
for book in library:
    if book.is_available:
        print(f"- {book.title} ({book.author})")

print("\\n--- Testing Borrow & Return ---")
library[0].borrow_book()
library[0].borrow_book()    # Trying to borrow again
library[0].return_book()''',
   "explain": [
     "First, we create a <code>Book</code> class to store the book's title, author's name and availability status using <code>__init__()</code>.",
     "Then, we define <code>borrow_book()</code> and <code>return_book()</code> methods that check whether a book is available, borrowed or returned, and update <code>is_available</code>.",
     "Finally, we create a list of books, display all available books and test the borrowing and returning functions using objects.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 8
{
 "no": 8,
 "title": "Number Guessing Game",
 "concepts": ["Classes & objects", "while loop", "if-elif-else", "return", "input()"],
 "programs": [
  {
   "name": "Number Guessing Game",
   "problem": "Create a game where the player must guess a secret number between 1 and 50 within a limited number of attempts, getting a hint after each wrong guess.",
   "inputs": ["20", "35", "30", "28", "27"],
   "code": '''class GuessingGame:
    def __init__(self, player_name, secret_number, max_attempts=5):
        self.player_name = player_name
        self.secret_number = secret_number
        self.max_attempts = max_attempts

    def play(self):
        print(f"Welcome, {self.player_name}! Guess the secret number (1-50). "
              f"You have {self.max_attempts} attempts.")
        attempts = 0

        while attempts < self.max_attempts:
            guess = int(input(f"Attempt {attempts + 1}/{self.max_attempts} - "
                              f"Enter your guess: "))
            attempts += 1

            if guess == self.secret_number:
                print(f"Correct! Congratulations {self.player_name}, "
                      f"you guessed it in {attempts} attempts!")
                return
            elif guess < self.secret_number:
                print("Too low! Try a higher number.")
            else:
                print("Too high! Try a lower number.")

        print(f"Game over! You've used all {self.max_attempts} attempts. "
              f"The secret number was {self.secret_number}.")


# Create a game and play it
game = GuessingGame("Player 1", 27)
game.play()''',
   "explain": [
     "First, we create a <code>GuessingGame</code> class to store the player's name, secret number and maximum number of attempts using <code>__init__()</code>.",
     "Then, we use a <code>while</code> loop and if-elif-else conditions to check the player's guess and display whether it is too high, too low or correct; <code>return</code> ends the game as soon as the guess is correct.",
     "Finally, we create a game object and call the <code>play()</code> method to let the player guess the number within 5 attempts. If all attempts are used, the secret number is revealed.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 9
{
 "no": 9,
 "title": "Log Incident Analyzer (Generators & Decorators)",
 "concepts": ["Decorators", "functools.wraps", "Generators (yield)", "enumerate()", "time.perf_counter()"],
 "programs": [
  {
   "name": "Log Incident Analyzer with Benchmark Decorator",
   "problem": "Scan log lines for ERROR or CRITICAL entries using a generator, print an incident summary, and measure how long the summary takes using a decorator.",
   "inputs": [],
   "code": '''import time
from functools import wraps


def benchmark(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        print(f"[{func.__name__}] completed in {(end - start) * 1000:.3f}ms")
        return result
    return wrapper


def stream_alerts(log_lines):
    for line_num, line in enumerate(log_lines, start=1):
        if "ERROR" in line or "CRITICAL" in line:
            yield (line_num, line.strip())


@benchmark
def generate_incident_summary(log_lines):
    alerts = list(stream_alerts(log_lines))

    print(f"Found {len(alerts)} critical incidents:")

    for line_no, msg in alerts:
        print(f"Line {line_no}: {msg}")

    return alerts


if __name__ == "__main__":
    simulate_logs = [
        "2026-11-27 10:00:01 INFO User login succeeded",
        "2026-11-27 10:01:14 WARNING High memory usage (82%)",
        "2026-11-27 10:02:45 ERROR Database connection timeout",
        "2026-11-27 10:05:00 CRITICAL Payment gateway unreachable",
    ]

    generate_incident_summary(simulate_logs)''',
   "explain": [
     "This program checks log lines and finds the lines containing ERROR or CRITICAL using a generator function, <code>stream_alerts()</code>, which <code>yield</code>s one matching line at a time together with its line number.",
     "It creates an incident summary showing the line numbers and messages of all critical incidents.",
     "The <code>@benchmark</code> decorator wraps the summary function, measures its execution time with <code>time.perf_counter()</code> and displays it in milliseconds; <code>@wraps</code> keeps the original function's name.",
   ],
   "note": "The time shown in the last line of the output changes slightly every time the program is run.",
  },
 ],
},
# ---------------------------------------------------------------- 10
{
 "no": 10,
 "title": "Multi-Product Billing System",
 "concepts": ["Lists", "Tuples", "for loop", "Accumulator variable", "f-string alignment"],
 "programs": [
  {
   "name": "Multi-Product Billing System",
   "problem": "Accept the details (name, quantity, price) of any number of products and print a properly formatted bill with the grand total.",
   "inputs": ["5",
              "Lip Gloss", "6", "499",
              "Compact Powder", "2", "579",
              "Eyeliner", "1", "119",
              "Mascara", "1", "129",
              "Hair Straightener", "2", "1999"],
   "code": '''items = []
grand_total = 0

n = int(input("Enter the number of products: "))

# Accept product details
for i in range(n):
    print(f"\\nProduct {i + 1}:")
    name = input("Enter product name: ")
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price per item: "))

    total = qty * price
    grand_total += total
    items.append((name, qty, price, total))

# Generate the final bill
print("\\n" + "=" * 52)
print(f"{'Item':<20} {'Qty':>5} {'Price':>12} {'Total':>12}")
print("-" * 52)

for name, qty, price, total in items:
    print(f"{name:<20} {qty:>5} {price:>12.2f} {total:>12.2f}")

print("=" * 52)
print(f"{'Grand Total:':<39} {grand_total:>12.2f}")
print("=" * 52)''',
   "explain": [
     "First, we create an empty list and a <code>grand_total</code> variable, then accept the number of products and each product's name, quantity and price using a <code>for</code> loop.",
     "Then, we calculate the total price of each product by multiplying quantity and price, add it to the grand total and store all product details in the list as tuples.",
     "Finally, we use another <code>for</code> loop to display all product details in a properly formatted bill (using alignment like <code>:&lt;20</code> and <code>:&gt;12.2f</code>) along with the grand total.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 11
{
 "no": 11,
 "title": "Shopping Bill with Discount",
 "concepts": ["Variables", "Arithmetic operations", "if-else", "f-strings", "Formatted output"],
 "programs": [
  {
   "name": "Shopping Bill with 10% Discount",
   "problem": "Accept the customer's name and the details of three products. Calculate the subtotal, apply a 10% discount if the bill is above ₹2,000 and display the complete bill.",
   "inputs": ["Risa",
              "Soap", "1", "12",
              "Coffee", "12", "11",
              "Sharpener", "1", "11"],
   "code": '''# Accept customer name
customer_name = input("Enter customer name: ")

# Accept details for Product 1
p1_name = input("\\nEnter Product 1 name: ")
p1_qty = int(input(f"Enter quantity of {p1_name}: "))
p1_price = float(input(f"Enter price of {p1_name} (₹): "))

# Accept details for Product 2
p2_name = input("\\nEnter Product 2 name: ")
p2_qty = int(input(f"Enter quantity of {p2_name}: "))
p2_price = float(input(f"Enter price of {p2_name} (₹): "))

# Accept details for Product 3
p3_name = input("\\nEnter Product 3 name: ")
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
print("\\n" + "=" * 40)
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
print("=" * 40)''',
   "explain": [
     "First, we accept the customer's name and the details of three products, including their names, quantities and prices.",
     "Then, we calculate the total price of each product, add them to get the subtotal and apply a 10% discount if the bill exceeds ₹2,000.",
     "Finally, we display the complete shopping bill with customer details, product-wise totals, discount and final bill amount.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 12
{
 "no": 12,
 "title": "Electricity Consumption Category",
 "concepts": ["input()", "Type conversion", "if-elif-else", "Input validation", "f-strings"],
 "programs": [
  {
   "name": "Electricity Consumption Category Checker",
   "problem": "Accept the customer's name and electricity units consumed, classify the consumption as Low, Medium, High or Very High and show a warning above 500 units.",
   "inputs": ["Karan", "1111"],
   "code": '''# Accept customer name and electricity units consumed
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

    print(f"\\nCustomer Name  : {customer_name}")
    print(f"Units Consumed : {units}")
    print(f"Category       : {category}")

    if units > 500:
        print("WARNING: Electricity consumption is above 500 units! "
              "Please conserve energy.")''',
   "explain": [
     "First, we accept the customer's name and electricity units consumed using <code>input()</code>, and reject negative units as invalid.",
     "Then, we use if-elif-else conditions to check the units and classify the electricity consumption as Low (≤ 100), Medium (≤ 300), High (≤ 500) or Very High (above 500).",
     "Finally, we display the customer's details and consumption category, and show a warning if the consumption is above 500 units.",
   ],
   "note": "Improvement: the category is stored in one variable, so the three <code>print()</code> lines are written only once instead of being repeated in every branch.",
  },
 ],
},
# ---------------------------------------------------------------- 13
{
 "no": 13,
 "title": "Weekly Step Counter",
 "concepts": ["Lists", "append()", "sum(), len(), max(), index()", "for loop", "if-else"],
 "programs": [
  {
   "name": "Weekly Step Counter & Target Tracker",
   "problem": "Accept the number of steps walked on each of 7 days, display the total, average and highest step count, and check on which days the 8,000-step target was achieved.",
   "inputs": ["2510", "1120", "3333", "5322", "10001", "12121", "11234"],
   "code": '''steps = []

# Accept daily step counts for 7 days and store them in a list
for day in range(1, 8):
    count = int(input(f"Enter steps walked on Day {day}: "))
    steps.append(count)

# Calculate total and average daily steps
total_steps = sum(steps)
average_steps = total_steps / len(steps)

# Find the day with the highest step count
highest_steps = max(steps)
highest_day = steps.index(highest_steps) + 1

print("\\n--- Weekly Step Summary ---")
print(f"Total Steps Walked  : {total_steps}")
print(f"Average Daily Steps : {average_steps:.2f}")
print(f"Highest Step Count  : {highest_steps} steps (Day {highest_day})")

# Display daily target achievement and count how many days met the target
target_days = 0
print("\\n--- Daily Target Check (8,000 Steps) ---")

for i in range(len(steps)):
    if steps[i] >= 8000:
        print(f"Day {i + 1} ({steps[i]} steps): Target Achieved")
        target_days += 1
    else:
        print(f"Day {i + 1} ({steps[i]} steps): Target Not Achieved")

print(f"\\nTotal Days Target Achieved: {target_days} out of 7")''',
   "explain": [
     "First, we use a <code>for</code> loop to accept daily step counts for 7 days and store them in a list using <code>append()</code>.",
     "Then, we calculate the total and average steps using <code>sum()</code> and <code>len()</code>, and find the highest steps and the corresponding day using <code>max()</code> and <code>index()</code>.",
     "Finally, we use another <code>for</code> loop with if-else to check whether the daily target of 8,000 steps is achieved and count the total days the target was met.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 14
{
 "no": 14,
 "title": "Password Strength Checker",
 "concepts": ["Strings", "for loop", "isdigit(), isupper()", "Boolean flags", "if-elif-else"],
 "programs": [
  {
   "name": "Password Strength Checker",
   "problem": "Accept a password and classify it as Weak, Medium or Strong based on its length and whether it contains a digit. Also display whether it contains at least one uppercase letter.",
   "inputs": ["Python2026"],
   "code": '''# Accept a password from the user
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
    print("Does not contain an uppercase letter.")''',
   "explain": [
     "First, we accept a password from the user and initialize two Boolean variables (<code>has_digit</code>, <code>has_upper</code>) to check whether it contains a digit and an uppercase letter.",
     "Then, we use a <code>for</code> loop with <code>isdigit()</code> and <code>isupper()</code> to check each character, and use if-elif-else conditions to classify the password: fewer than 8 characters is Weak, 8 or more without a digit is Medium, and 8 or more with a digit is Strong.",
     "Finally, we check and display whether the password contains at least one uppercase letter.",
   ],
  },
 ],
},
# ---------------------------------------------------------------- 15
{
 "no": 15,
 "title": "Cinema Hall Ticket Booking System",
 "concepts": ["while True loop", "break & continue", "if-elif-else", "Arithmetic & discounts", "Accumulator variable"],
 "programs": [
  {
   "name": "Cinema Hall Ticket Booking System",
   "problem": "Repeatedly show a ticket menu, calculate the ticket price based on the customer's age, apply a 15% discount for 5 or more tickets, and display the total collection for the day when the user exits.",
   "inputs": ["1", "25", "1", "1", "8", "6", "2", "4"],
   "code": '''total_collection = 0.0

while True:
    # Display the menu of ticket categories
    print("\\n--- Cinema Hall Ticket Menu ---")
    print("1. Child (Under 12): ₹120")
    print("2. Adult (12 to 59): ₹200")
    print("3. Senior Citizen (60+): ₹150")
    print("4. Exit & Show Total Collection")

    choice = input("\\nEnter '1' to book tickets or '4' to exit: ")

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
        print(f"\\nCategory: {category} | Tickets: {num_tickets}")
        print(f"Subtotal: ₹{subtotal:.2f} | 15% Bulk Discount: -₹{discount:.2f}")
    else:
        final_amount = subtotal
        print(f"\\nCategory: {category} | Tickets: {num_tickets}")

    print(f"Total Booking Amount: ₹{final_amount:.2f}")

    # Add to overall cinema collection
    total_collection += final_amount

# Display total collection upon exit
print("\\n" + "=" * 38)
print(f"Total Collection for the Day: ₹{total_collection:.2f}")
print("=" * 38)''',
   "explain": [
     "First, we initialize the total collection and use a <code>while True</code> loop to repeatedly display the cinema ticket menu until the user chooses to exit (<code>break</code>); invalid choices are skipped with <code>continue</code>.",
     "Then, we accept the customer's age and number of tickets, calculate the ticket price using if-elif-else and apply a 15% discount if 5 or more tickets are booked.",
     "Finally, we add each booking amount to the total collection and display the cinema's total earnings when the user exits.",
   ],
  },
 ],
},
]
