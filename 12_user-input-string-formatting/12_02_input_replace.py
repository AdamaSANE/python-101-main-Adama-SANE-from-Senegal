# Write a script that takes a string of words and a symbol from the user.
# Replace all occurrences of the first letter with the symbol. For example:
#
# String input: more python programming please
# Symbol input: §
# Result: §ore python progra§§ing please
string_input = input("Enter a string of words: ")
symbol_input = input("Enter a symbol to replace the first letter: ")
first_letter = string_input[0]
result = string_input.replace(first_letter, symbol_input)
print("Result:", result)
