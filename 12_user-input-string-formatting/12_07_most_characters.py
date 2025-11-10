# Write a script that takes three strings from the user
# and prints the longest string together with its length.
#
# Example Input:
#     hello
#     world
#     greetings
#
# Example Output:
#     9, greetings
# Get three strings from the user
three_strings = input("Enter three strings separated by spaces: ").split()

# Check if exactly three strings were provided
if len(three_strings) != 3:
    print("Please enter exactly three strings.")
else:
    # Unpack the strings
    string1, string2, string3 = three_strings

    # Find the longest string
    longest_string = string1
    if len(string2) > len(longest_string):
        longest_string = string2
    if len(string3) > len(longest_string):
        longest_string = string3

    # Print the length and the longest string
    print(f"{len(longest_string)}, {longest_string}")
