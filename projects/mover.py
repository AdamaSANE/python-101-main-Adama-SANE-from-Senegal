# Write a script that moves all files with the .png extension
# from one folder to another

# Import pathlib

# Find the path to my Desktop

# Create a new folder

# Filter for screenshots only

# Create a new path for each file

# Move the screenshot there
# 🧩 Move all .png files from one folder to another
# Using only pathlib (no shutil)

from pathlib import Path
print("=" * 40)
# Step 1: Find the path to your Desktop
desktop = Path.home() / "Desktop"
print("Desktop path:", desktop)

# Step 2: Create a destination folder
destination = desktop / "Moved_PNGs"
destination.mkdir(exist_ok=True)  # Create folder if it doesn’t exist
print("Destination folder created:", destination)

# Step 3: Choose the source folder (where to look for .png files)
source = desktop  # You can change this if needed

# Step 4: Loop through all .png files in the source folder
for file in source.glob("*.png"):
    print("Found:", file.name)

    # Step 5: Create a new path in the destination folder
    new_path = destination / file.name

    # Step 6: Move the file (rename = move)
    file.rename(new_path)

    print("Moved to:", new_path)

print("✅ All PNG files have been moved successfully!")
print("=" * 40)