import random

print("Welcome to the Number Guessing Game!")
print("You must guess number between 1 and a max number of your choice. Can you guess it?")




def guess():
    max_number = int(input("Enter max number: ").strip())
    secret = random.randint(1, max_number)
    attempts = 0
    while True:
        user_guess = int(input("Enter your guess: ").strip())
        attempts +=1

        if user_guess < 1 or user_guess > max_number:            
            print(f"Invalid input. Please enter a number between 1 and {max_number}.")
            continue

        elif user_guess > secret:
            print("Too high! Try again.")

        elif user_guess < secret:
            print("Too low! Try again.")

        elif user_guess == secret:
            print(f"Congratulations! You've guessed the number in {attempts} attempts.")
            break

def play_again_function():
    while True:
        play_again = input("Do you want to play again? (yes/no): ").strip()

        if play_again.lower() == "yes":
            guess()  

        elif play_again.lower() == "no":
            print("Thanks for playing! Goodbye!")
            break

        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

guess()
play_again_function()
        