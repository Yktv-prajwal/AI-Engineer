# Number Guessing Game

import random

secret_Number = random.randint(1,10)

while True:
    guess=int(input("Guess a Number Between 1 to 10:"))
    if guess == secret_Number:
        print("Congratulations! You Guessed the Correct Number")
        break
    elif guess < secret_Number:
        print("Your Guess is Low, Try Again")
else:
    print("Your Guess is High, Try Again")

import random

secret_Number = random.randint(1,10)
print("Note : You have only 3 chances to guess the correct number")
for guess in range(3):
    guess=int(input("Guess a Number Between 1 to 10:"))
    if guess == secret_Number:
        print("Congratulations! You Guessed the Correct Number")
        break
    elif guess < secret_Number:
        print("Your Guess is Low, Try Again")
    elif guess > secret_Number:
        print("Your Guess is High, Try Again")
else:
    print("Your Secret Number is", secret_Number)