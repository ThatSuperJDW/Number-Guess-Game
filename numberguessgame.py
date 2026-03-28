import random

print("Welcome to the Number Guessing Game!")
print("You must guess number between 1 and a max number of your choice. Can you guess it?")

def guess():
    # ask the user for a max number and generate a secret number within that range
    max_number = int(input("Enter max number: ").strip())
    secret = random.randint(1, max_number)
    attempts = 0  # tracks how many guesses the user has made

    while True:
        user_guess = int(input("Enter your guess: ").strip())
        attempts += 1

        # validate that the guess is within the valid range
        if user_guess < 1 or user_guess > max_number:            
            print(f"Invalid input. Please enter a number between 1 and {max_number}.")

        # give hints if the guess is too high or too low
        elif user_guess > secret:
            print("Too high! Try again.")

        elif user_guess < secret:
            print("Too low! Try again.")

        # correct guess — show attempts and ask to play again
        elif user_guess == secret:
            print(f"Congratulations! You've guessed the number in {attempts} attempts.")
            play_again_function()
            break

def play_again_function():
    # ask the user if they want to play again and validate their answer
    while True:
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()

        if play_again in ("yes", "y"):
            guess()  # restart the game

        elif play_again in ("no", "n"):
            print("Thanks for playing! Goodbye!")
            break

        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

# start the game
guess()