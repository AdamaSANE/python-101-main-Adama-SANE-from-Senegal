# Take in a number between 1 and 12 from the user
# and print the name of the associated month:
# "January", "February", ... "December"
# Print "Error" if the number from the user is not between 1 and 12.
# Use a nested `if` statement.
user_number = int(input("Enter a number between 1 and 12: "))

if 1 <= user_number <= 12:
    if user_number == 1:
        print("January")
    elif user_number == 2:
        print("February")
    elif user_number == 3:
        print("March")
    elif user_number == 4:
        print("April")
    elif user_number == 5:
        print("May")
    elif user_number == 6:
        print("June")
    elif user_number == 7:
        print("July")
    elif user_number == 8:
        print("August")
    elif user_number == 9:
        print("September")
    elif user_number == 10:
        print("October")
    elif user_number == 11:
        print("November")
    else:
        print("December")
else:
    print("Error")
