import random

# Welcome message
print("==============================")
print("     WELCOME TO HANGMAN")
print("==============================")
print("Guess the secret word!")
print("You have only 6 incorrect guesses.")

# List of five predefined words
words = ["apple", "tiger", "house", "python", "chair"]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Count incorrect guesses
incorrect_guesses = 0
max_guesses = 6

# Main game loop
while incorrect_guesses < max_guesses:

    # Display hidden and guessed letters
    display_word = ""

    for letter in secret_word:

        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nGuess the word:", display_word)

    # Check if player has won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        break

    # Get input from player
    guess = input("Enter one letter: ").lower()

    # Check valid input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check the guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

    print("Incorrect guesses:", incorrect_guesses)

else:
    print("\nGame Over! You lost.")

# Display the correct word
print("The correct word was:", secret_word)
print("\nThank you for playing!")
