# Write a script that takes a string input from a user
# and prints a total count of how often each individual vowel appeared.
input_user = input("Please enter a string: ").lower()
vowels = "aeiou"
for vowel in vowels:
    count = input_user.count(vowel)
    print(f"The vowel '{vowel}' appeared {count} time(s).")
