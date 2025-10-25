import random

# List of possible words
words = ["KUNAL", "PYTHON", "GAME", "COMPUTER"]

# Pick one random word
word = random.choice(words)

# Game setup
guessed_letters = []
attempts = 6  # number of wrong attempts allowed

# Function to show guessed word progress
def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display

# Start of game
print("Welcome to the Word Guessing World!")

while attempts > 0:
    print("\nWord:", display_word(word, guessed_letters))
    print("Attempts left:", attempts)

    # Ask player for a guess
    guess = input("Guess a letter: ").upper()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    # Check for repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    # Add guess to list
    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("✅ Good guess!")
    else:
        print("❌ Wrong guess!")
        attempts -= 1

    # Check if player has guessed the full word
    if all(letter in guessed_letters for letter in word):
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

# If player runs out of attempts
if attempts == 0:
    print("\n😢 Out of attempts! The correct word was:", word)


    
















