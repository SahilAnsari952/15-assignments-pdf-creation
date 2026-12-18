"""
Assignment 7: Library Book Management
Library Book Borrow & Return System

Problem Statement:
Create a Book class that keeps track of whether a book is available, and
allows books to be borrowed and returned.
"""

class Book:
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

print("\n--- Testing Borrow & Return ---")
library[0].borrow_book()
library[0].borrow_book()    # Trying to borrow again
library[0].return_book()
