# Write a Hangman game in Python.
# Users should have a limited amount of attempts to guess a pre-defined word.
# Print feedback to the user when they made a guess,
# and keep track of and communicate their remaining attempts.

# Hard-code a word that needs to be guessed in the script

# Print an explanation to the user

# Display the word as a sequence of blanks, e.g. "_ _ _ _ _" for "hello"

# Ask for user input

# Allow only single-character alphabetic input

# Create a counter for how many tries a user has

# Keep asking them for their guess until they won or lost

# When they find a correct character, display the blank with the word
#   filled in, e.g.: "_ e _ _ _" if they guessed "e" from "hello"

# Display a winning message and the full word if they win

# Display a losing message and quit the game if they don't make it

print("=" * 40)
secret_word = "python"

print("Welcome to Hangman!")
print("You have 6 attempts to guess the word.")
display_word = ["_"] * len(secret_word)
attempts = 6
guessed_letters = []
while attempts > 0 and "_" in display_word:
    print("\nCurrent word: " + " ".join(display_word))
    print(f"Remaining attempts: {attempts}")
    guess = input("Please enter a single letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input. Please enter a single alphabetic character.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try again.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print(f"Good job! '{guess}' is in the word.")
        for index, letter in enumerate(secret_word):
            if letter == guess:
                display_word[index] = guess
    else:
        attempts -= 1
        print(f"Sorry, '{guess}' is not in the word.")
        if attempts == 0:
            print(f"You've run out of attempts! The word was '{secret_word}'. Game over.")
            break
else:
    print(f"\nCongratulations! You've guessed the word: '{secret_word}'")
    print(f"Game over! The word was: '{secret_word}'")
print("Thank you for playing Hangman!")
print("=" * 40)