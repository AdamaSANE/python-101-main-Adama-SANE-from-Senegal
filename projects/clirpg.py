# Build a CLI RPG game following the instructions from the course.

# Ask the player for their name.

# Display a message that greets them and introduces them to the game world.

# Present them with a choice between two doors.

# If they choose the left door, they'll see an empty room.

# If they choose the right door, then they encounter a dragon.
 
# In both cases, they have the option to return to the previous room or interact further.

# When in the seemingly empty room, they can choose to look around. If they do so, they will find a sword. They can choose to take it or leave it.

# When encountering the dragon, they have the choice to fight it.

# If they have the sword from the other room, then they will be able to defeat it and win the game.

# If they don't have the sword, then they will be eaten by the dragon and lose the game.
print("=" * 40)
print("Welcome to the CLI RPG Game!")
# CLI RPG Game with a while loop to allow quitting

# Ask for the player's name
name = input("Enter your name, brave adventurer: ")
print(f"Welcome, {name}, to the land of Pythonia! Your quest begins now.")

has_sword = False  # Track if the player has a sword

# Game loop
while True:
    # Offer a way to quit
    print("\nYou see two doors: one on the left and one on the right.")
    print("Type 'quit' at any time to end your adventure.")
    choice = input("Which do you choose? (left/right/quit): ").lower()

    # Quit condition
    if choice == "quit":
        print("You decide to leave the dungeon. Farewell, adventurer!")
        break

    # Left door logic
    elif choice == "left":
        print("\nYou enter an empty room.")
        action = input("Do you want to look around? (yes/no): ").lower()

        if action == "yes":
            print("You find a shiny sword lying on the ground.")
            take_sword = input("Do you want to take the sword? (yes/no): ").lower()
            if take_sword == "yes":
                has_sword = True
                print("You have taken the sword. It feels powerful in your hands.")
            else:
                print("You leave the sword behind.")
        else:
            print("You decide not to look around and leave the room.")

        print("You return to the previous room.")

    # Right door logic
    elif choice == "right":
        print("\nYou enter a room and encounter a fierce dragon!")
        action = input("Do you want to fight the dragon? (yes/no): ").lower()

        if action == "yes":
            if has_sword:
                print("With your sword, you bravely fight the dragon and emerge victorious! 🐉⚔️")
                print("You win the game! Congratulations, hero!")
                break  # End the game after winning
            else:
                print("Without a weapon, the dragon overpowers you. You have been eaten! 💀")
                print("Game over.")
                break  # End the game after losing
        else:
            print("You choose to flee from the dragon and escape safely.")

    # Invalid input
    else:
        print("Please choose 'left', 'right', or 'quit'.")

print("=" * 40)
