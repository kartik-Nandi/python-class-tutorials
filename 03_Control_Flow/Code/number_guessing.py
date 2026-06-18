# number_guessing.py - Fun Number Guessing Game
# Combines loops, conditions, random numbers

import random

print("=== Number Guessing Game ===\n")

# Game settings
secret_number = random.randint(1, 100)
max_attempts = 7
attempts = 0

print(f"I'm thinking of a number between 1 and 100.")
print(f"You have {max_attempts} attempts to guess it!\n")

# Game loop
while attempts < max_attempts:
    # Get player's guess
    guess = input(f"Attempt {attempts + 1}/{max_attempts}: Enter your guess: ")
    
    # Check if input is a number
    if not guess.isdigit():
        print("   Please enter a valid number!\n")
        continue
    
    guess = int(guess)
    attempts += 1
    
    # Check guess
    if guess == secret_number:
        print(f"\n Congratulations! You guessed it in {attempts} attempt(s)!")
        print(f"The number was {secret_number}!")
        break
    elif guess < secret_number:
        print("   Too low! Try higher. ")
    else:
        print("   Too high! Try lower. ")
    
    # Tell player how many attempts left
    remaining = max_attempts - attempts
    if remaining > 0:
        print(f"   {remaining} attempt(s) remaining\n")
    else:
        print(f"\n Game Over! The number was {secret_number}.")
        print("Better luck next time!")

# Show score
if guess == secret_number:
    if attempts <= 3:
        print(" Excellent! You're a genius!")
    elif attempts <= 5:
        print(" Great job! Good guessing!")
    else:
        print(" Well done! You got it!")

print("\nThanks for playing! ")