"""
Assignment 8: Number Guessing Game
Number Guessing Game

Problem Statement:
Create a game where the player must guess a secret number between 1 and 50
within a limited number of attempts, getting a hint after each wrong guess.
"""

class GuessingGame:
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
game.play()
