import random

secret = random.randint(1, 20)
guess = input("Guess a number from 1 to 20: ")

if guess == str(secret):
    print("You got it!")
else:
    print("Nope.")
