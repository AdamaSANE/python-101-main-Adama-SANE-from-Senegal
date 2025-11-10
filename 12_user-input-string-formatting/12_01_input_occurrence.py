# Write a script that takes a string of words and a letter from the user.
# Find the index of first occurrence of the letter in the string. For example:
#
# String input: hello world
# Letter input: o
# Result: 4
# Demander à l'utilisateur une chaîne de mots
string_u = input("Please enter a string of words: ")

# Demander à l'utilisateur une lettre
letter = input("Please enter a letter: ")

# Trouver l'indice de la première occurrence de la lettre
index = string_u.find(letter)

# Afficher le résultat
if index != -1:
    print(f"Result: {index}")
else:
    print(f"The letter '{letter}' is not found in the string.")