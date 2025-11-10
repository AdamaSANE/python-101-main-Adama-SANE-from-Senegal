# Move and rename all .png files on your Desktop

# Identify all screenshots on your Desktop

# Create a new directory

# Move and rename all screenshots
import pathlib

# Ask for folder to process
folder_path = pathlib.Path(input("Enter the folder path to rename files: "))

# Ask for base name for files
base_name = input("Enter the base name for the files: ")

# Count files and rename them
counter = 1 

for  item in folder_path.iterdir():
    if item.is_file():
        # Keep the original file extension
        extension = item.suffix

        # Create new file name
        new_name = f"{base_name}_{counter}{extension}"
        new_path = folder_path / new_name

        # Rename the file
        item.rename(new_path) 
        print(f"Renamed: {item.name} to {new_name}")
        counter += 1

print(f"Renaming completed! Total files renamed: {counter - 1}")