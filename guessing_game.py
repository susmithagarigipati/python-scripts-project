import random

number = random.randint(1, 100)

while True:
    guess = int(input("Guess a number: "))

    if guess == number:
        print("Correct!")
        break
    elif guess < number:
        print("Too Low")
    else:
        print("Too High")