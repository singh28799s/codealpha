import random

# List of predefined words
words = ["python", "apple", "house", "table", "java"]

# Randomly choose a word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum wrong guesses
max_wrong_guesses = 6
wrong_guesses = 0

print("===== HANGMAN GAME =====")

# Game loop
while wrong_guesses < max_wrong_guesses:

    # Display guessed word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check win condition
    if "_" not in display_word:
        print("\nCongratulations! You guessed the word.")
        break

    # Take input from user
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    # Add guessed letter
    guessed_letters.append(guess)

    # Check correct or wrong guess
    if guess in word:
        print("Correct Guess!")
    else:
        wrong_guesses += 1
        print("Wrong Guess!")
        print("Remaining Chances:", max_wrong_guesses - wrong_guesses)

# Lose condition
if wrong_guesses == max_wrong_guesses:
    print("\nGame Over!")
    print("The correct word was:", word)