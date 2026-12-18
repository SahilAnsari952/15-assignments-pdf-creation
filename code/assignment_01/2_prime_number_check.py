"""
Assignment 1: Basic Python Programs
Program 2: Prime Number Check

Problem Statement:
Write a function that checks whether a given number is prime.
"""

def is_prime_quick(n):
    if n <= 1:
        return False
    return all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))


print("Is 15 prime?", is_prime_quick(15))
print("Is 17 prime?", is_prime_quick(17))
