# Challenge yourself and practice learning from outside resources
# by following this tutorial to build a maze generator:
# https://medium.com/swlh/fun-with-python-1-maze-generator-931639b4fb7e

# 🎯 Simple Maze Generator (no functions)
# Inspired by: https://medium.com/swlh/fun-with-python-1-maze-generator-931639b4fb7e

print("=" * 40)
import random
from colorama import Fore, Style, init

init()

height = 15
width = 25

# Step 1: Create the grid full of walls
maze = []
for i in range(height):
    row = []
    for j in range(width):
        row.append('#')  # '#' means wall
    maze.append(row)

# Step 2: Choose a random starting point (odd coordinates)
start_y = random.randrange(1, height, 2)
start_x = random.randrange(1, width, 2)
maze[start_y][start_x] = ' '  # empty path

# Step 3: Create a list of walls
walls = []
if start_y > 1:
    walls.append([start_y - 1, start_x])
if start_y < height - 2:
    walls.append([start_y + 1, start_x])
if start_x > 1:
    walls.append([start_y, start_x - 1])
if start_x < width - 2:
    walls.append([start_y, start_x + 1])

# Step 4: Maze generation loop
while walls:
    wy, wx = walls.pop(random.randint(0, len(walls) - 1))

    if 0 < wy < height - 1 and 0 < wx < width - 1:
        # Check if it can become a path
        neighbors = 0
        if maze[wy - 1][wx] == ' ':
            neighbors += 1
        if maze[wy + 1][wx] == ' ':
            neighbors += 1
        if maze[wy][wx - 1] == ' ':
            neighbors += 1
        if maze[wy][wx + 1] == ' ':
            neighbors += 1

        if neighbors == 1:
            maze[wy][wx] = ' '
            # Add nearby walls to list
            if wy > 1 and maze[wy - 1][wx] == '#':
                walls.append([wy - 1, wx])
            if wy < height - 2 and maze[wy + 1][wx] == '#':
                walls.append([wy + 1, wx])
            if wx > 1 and maze[wy][wx - 1] == '#':
                walls.append([wy, wx - 1])
            if wx < width - 2 and maze[wy][wx + 1] == '#':
                walls.append([wy, wx + 1])

# Step 5: Create entrance and exit
maze[0][1] = ' '
maze[height - 1][width - 2] = ' '

# Step 6: Display the maze
print("=" * (width + 2))
for row in maze:
    print("".join(row))
print("=" * (width + 2))

print("=" * 40)