# Number Guessing Game

import random

num = random.randint(1,100)
guess = int(input("Enter your guess between 1 and 100: "))

while guess != num:
    if guess < num:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    guess = int(input("Enter your guess between 1 and 100: "))
print("Congratulations! You've guessed the correct number.")