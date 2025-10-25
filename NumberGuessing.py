import random

print("Welcome to the number guessing game")
print("I am thinking of a number between 1 to 100")

secret_number = random.randint(1,100)

attempts = 10

while attempts > 0:
    print(f"\n You have {attempts} attempts left. ")
    guess = int(input("Make a guess: "))


    if guess == secret_number:
        print("Congrulations you have won the game")
        break
    elif guess < secret_number:
        print("Too Low, Try again.")
    else:
        print("Too high, Try again")

    attempts -=1

if attempts == 0:
    print(f"You ran out of attempts, the  number was {secret_number}")