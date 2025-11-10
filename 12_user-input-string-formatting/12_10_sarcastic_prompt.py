# Create a sarcastic program that asks a user for their honest opinion,
# then prints the same sentence back to them in aLtErNaTiNg CaPs.
user_opinion = input("Please share your honest opinion: ")

sarcastic_response = ''
index = 0  # To track the position of alphabetic characters

for char in user_opinion:
    if char.isalpha():  # Check if the character is a letter
        if index % 2 != 0:
            sarcastic_response += char.upper()
        else:
            sarcastic_response += char.lower()
        index += 1  # Increment index only for alphabetic characters
    else:
        sarcastic_response += char  # Non-alphabetic characters remain unchanged

print(f"Wow, such a profound opinion: {sarcastic_response}")
