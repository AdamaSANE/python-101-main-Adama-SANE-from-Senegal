# Write a script that searches a folder you specify (as well as its subfolders, up
# to two levels deep) and compiles a list of all `.jpg` files contained in there.
# The list should include the complete path of each `.jpg` file.
# 
# You should train:
# 
# - Using `for` loops
# - Using conditional statements
# - Working with `pathlib`
# - Thinking about nested loops
# 
# If you are feeling bold, create a list containing each type of file extension
# you find in the folder.
# Start with a small folder to make it easy to check whether your program is
# working correctly. Then search a bigger folder.
# This program should work for any specified folder on your computer.


# Import pathlib to work with file paths
import pathlib

# Ask the user to enter the folder path to search
path = pathlib.Path(input("Enter the folder path to search for .jpg files: "))

# Level 0: loop through all items in the main folder
for item in path.iterdir():
    # Check if the item is a file
    if item.is_file():
        # Check if the file has a .jpg extension
        if item.suffix == ".jpg":
            # Print the full path of the file
            print(item.resolve())

    # If the item is a folder (level 1)
    elif item.is_dir():
        # Loop through all items in the subfolder
        for sub_item in item.iterdir():
            # Check if it is a file
            if sub_item.is_file():
                # Check if the file has a .jpg extension
                if sub_item.suffix == ".jpg":
                    # Print the full path
                    print(sub_item.resolve())

            # If it is a sub-sub-folder (level 2)
            elif sub_item.is_dir():
                # Loop through all items in the sub-sub-folder
                for sub_sub_item in sub_item.iterdir():
                    # Check if it is a file
                    if sub_sub_item.is_file():
                        # Check if the file has a .jpg extension
                        if sub_sub_item.suffix == ".jpg":
                            # Print the full path
                            print(sub_sub_item.resolve())
