# Proof that the following file is a .pdf file using a `for` loop.
# - Don't use the string method you've used to solve this before!
# - Don't use the `in` keyword to look for a sub-string!
# - Don't use any string slicing technique either!
#
# You'll see that it'll be tricky to solve this challenge with a loop :)
# Remember to use also other techniques you've learned,
# for example flags and conditional statements.

filename = "operators.pdf"

dot_found = False
extension = ""

for char in filename:
    if dot_found:
        extension += char
    if char == ".":
        dot_found = True

if extension == "pdf":
    print("This is a PDF file.")
else:
    print("This is not a PDF file.")
# Explanation:
# 1. We initialize a flag `dot_found` to track when we encounter the dot in the filename.
# 2. We also initialize an empty string `extension` to build the file extension.
# 3. We loop through each character in the filename.
# 4. If we have found the dot, we start appending characters to the `extension` string.
# 5. If we encounter a dot, we set the `dot_found   