import random
num = random.randint(1, 10)
guess = None
attempts = 0
max_attempts = 5

print("="*50)
print("\nWelcome to the 'Guess the Number' game!\n")
while guess != num and attempts < max_attempts:
    remaining = max_attempts - attempts
    print(f"You have {remaining} / {max_attempts} attempts left.")
    guess = int(input("Guess a number between 1 and 10: "))
    attempts += 1
    if guess == num:
        print("🎉 Congratulations! You guessed the correct number.")
        break
    else:
        print("❌ Wrong guess. Try again!")
if attempts == max_attempts:
    print(f"😢 Sorry, you've used all your attempts. The correct number was {num}.")
