# Write a script that walks through a nested folder structure 
# and prints out all the Python files it can find.
# Run it in your labs folder and add formatting for nicer viewing.

import pathlib

print("\n===================================")
print("🐍 Python File Scanner")
print("===================================\n")

# Define the root folder (you can replace '.' with 'labs')
path = pathlib.Path(".")

count = 0

# Walk recursively through all subfolders
for file in path.rglob("*.py"):  # rglob() = recursive glob
    print(f"📄 {file.relative_to(path).as_posix()}")
    count += 1

print("\n-----------------------------------")
print(f"✅ Total Python files found: {count}")
print("-----------------------------------")
print("End of Scan ✅")
print("===================================\n")
