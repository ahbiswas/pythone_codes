import random
target = random.randint(1, 100)
attempts = 0
print("Guess the number between 1 and 100.")
while True:
    guess = int(input("Enter your guess: "))
    attempts += 1
    if guess > target:
        print("Too high!")
    elif guess < target:
        print("Too low!")
    else:
        print(f"Correct! You guessed the number is {target} in {attempts} attempts.")
        break
