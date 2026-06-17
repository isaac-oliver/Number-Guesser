print("Welcome to Isaac's number guessing game!")
import random
numb = random.randint(1, 100)
guess = int(input("Guess a number between 1 and 100: "))

while guess != numb:
    print("This is your guess: " + str(guess))
    if guess < numb:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    guess = int(input("Guess a number between 1 and 100: "))

print("Congratulations! You guessed the number!")
print("The number was: " + str(numb))
