# Ask your user for a number between 0 and 1,000,000,000.
# Use a `while` loop to find the number. When the number is found,
# exit the loop and print the number to the console.
user_number = int(input("Please enter a number between 0 and 1,000,000,000: "))

current_number = 0

while current_number <= 1000000000:
    if current_number == user_number:
        print(f"Number found: {current_number}")
        break  # Exit the loop when the number is found
    current_number += 1
else:
    print("Number not found within the range.")

