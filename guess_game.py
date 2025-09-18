
import random

def guessing_game():
    number_to_guess = random.randint(1, 100)
    attempts = 0

    while True:
        user_guess = input("Guess a number between 1 and 100 (or 'q' to quit): ")
        if user_guess.lower() == 'q':
            print("Okay, the number was {}.".format(number_to_guess))
            break
        if not user_guess.isdigit():
            print("Invalid input. Please enter a number or 'q' to quit.")
            continue
        user_guess = int(user_guess)
        attempts += 1
        if user_guess < number_to_guess:
            print("Too low! Try again.")
        elif user_guess > number_to_guess:
            print("Too high! Try again.")
        else:
            print("Congratulations! You found the number in {} attempts.".format(attempts))
            break

guessing_game()