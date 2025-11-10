# Hangman game allowing full word guesses

word_to_guess = "python"
word_length = len(word_to_guess)
display_word = "_" * word_length
tries = 6
guessed_letters = ""

print("Welcome to Hangman!")
print(f"The word to guess has {word_length} letters.")
print(display_word)

while tries > 0 and display_word != word_to_guess:
    guess = input("Guess a letter or the full word: ").lower()

    # Check if user guessed the whole word
    if len(guess) > 1:
        if guess == word_to_guess:
            display_word = word_to_guess
            break
        else:
            tries -= 1
            print(f"Wrong word! You have {tries} tries left.")
            continue

    # Validate single-letter input
    if not guess.isalpha():
        print("Please enter letters only.")
        continue

    if guess in guessed_letters:
        print(f"You already guessed '{guess}'.")
        continue

    guessed_letters += guess

    # Update display_word
    new_display = ""
    found = False
    for i in range(word_length):
        if word_to_guess[i] == guess:
            new_display += guess
            found = True
        else:
            new_display += display_word[i]
    display_word = new_display

    if found:
        print("Correct guess!")
    else:
        tries -= 1
        print(f"Wrong guess! You have {tries} tries left.")

    print(display_word)

# End of game
if display_word == word_to_guess:
    print(f"Congratulations! You guessed the word: {word_to_guess}")
else:
    print(f"Too bad! The word was: {word_to_guess}")
