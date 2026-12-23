import random

number = random.randint(1, 100)
attempts = 0
won = False

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100.")
print("You have 7 attempts.")

while attempts < 7:
    guess = int(input("\nEnter your guess: "))
    attempts += 1

    if guess == number:
        won = True
        break
    elif guess > number:
        print("Too high! Try a smaller number.")
    else:
        print("Too low! Try a bigger number.")

if won:
    print("\nCongratulations! You guessed it!")
    print("Number of attempts:", attempts)
else:
    print("\nSorry! You've used all 7 attempts.")
    print("The correct number was:", number)

print("Thanks for playing!")
