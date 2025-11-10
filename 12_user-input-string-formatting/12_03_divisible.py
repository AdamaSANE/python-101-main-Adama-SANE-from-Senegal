# Write a program that takes a number between 1 and 1,000,000,000
# from the user and determines whether it is divisible by 3 using an `if` statement.
# Print the result.
user = input("Enter a number between 1 and 1,000,000,000: ")

if user.isdigit():
    number = int(user)
    if 1 <= number <= 1_000_000_000:
        if number % 3 == 0:
            print(f"{number} is divisible by 3.")
        else:
            print(f"{number} is not divisible by 3.")
    else:
        print("The number must be between 1 and 1,000,000,000.")
else:
    print("Please enter a valid integer.")

