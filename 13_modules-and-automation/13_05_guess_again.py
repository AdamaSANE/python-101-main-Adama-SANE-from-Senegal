# Re-create the guess-my-number game from scratch. Don't peek!
# This time, give your players only a certain amount of tries 
# before they lose.
import random


number_to_guess = random.randint(1, 10)
max_attempts = 5
attempts = 0


print("\n================================")
print("🎯 Welcome to the 'Guess My Number' game!")
print("I'm thinking of a number between 1 and 10.")
print(f"You have {max_attempts} tries to guess it.\n")

while attempts < max_attempts:
    guess = int(input("Enter your guess (between 1 and 10): "))
    attempts += 1
    if guess < number_to_guess:
        print("Too low!")
    elif guess > number_to_guess:
        print("Too high!")
    else:
        print(f"🎉 Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts.")
        break
    remaning = max_attempts - attempts
    if remaning > 0:
        print(f"You have {remaning} attempts left.\n")
    else:
        print(f"😞 You've used all your attempts. The number was {number_to_guess}. Better luck next time!")