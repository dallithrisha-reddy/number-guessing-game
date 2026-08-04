"""
Number Guessing Game
---------------------
A simple Python game where the user guesses a randomly generated number
within a given range. The program gives hints (higher/lower) and tracks
the number of attempts taken.
"""

import random


def get_valid_guess(low, high):
    """Prompt the user until a valid integer within range is entered."""
    while True:
        raw = input(f"Enter your guess ({low}-{high}): ").strip()
        if not raw.lstrip("-").isdigit():
            print("Please enter a valid whole number.")
            continue

        guess = int(raw)
        if guess < low or guess > high:
            print(f"Your guess must be between {low} and {high}.")
            continue

        return guess


def play_game(low=1, high=100, max_attempts=None):
    """Run a single round of the number guessing game."""
    secret_number = random.randint(low, high)
    attempts = 0

    print("\nWelcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between {low} and {high}.")
    if max_attempts:
        print(f"You have {max_attempts} attempts to guess it.\n")
    else:
        print("Guess as many times as you need.\n")

    while True:
        guess = get_valid_guess(low, high)
        attempts += 1

        if guess == secret_number:
            print(f"\nCongratulations! You guessed it in {attempts} attempt(s).")
            break
        elif guess < secret_number:
            print("Too low! Try a higher number.\n")
        else:
            print("Too high! Try a lower number.\n")

        if max_attempts and attempts >= max_attempts:
            print(f"\nOut of attempts! The number was {secret_number}.")
            break

    return attempts


def main():
    play_again = "y"
    while play_again.lower() == "y":
        play_game(low=1, high=100, max_attempts=10)
        play_again = input("\nPlay again? (y/n): ").strip()

    print("Thanks for playing! Goodbye.")


if __name__ == "__main__":
    main()
