# Maze Game (Console Version)

maze = [
    ['|', '-', '-', '-', '-', '-', '|'],
    ['|', 'P', ' ', ' ', '|', 'E', '|'],
    ['|', ' ', '|', ' ', '|', ' ', '|'],
    ['|', ' ', '|', ' ', ' ', ' ', '|'],
    ['|', '-', '-', '-', '-', '-', '|']
]

# Find player position
def find_player():
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if maze[i][j] == 'P':
                return i, j

# Print maze
def print_maze():
    for row in maze:
        print(' '.join(row))
    print()

# Move player
def move(dx, dy):
    x, y = find_player()
    new_x = x + dx
    new_y = y + dy

    # Check next position
    if maze[new_x][new_y] == '#':
        print("Wall ❌")
        return False

    if maze[new_x][new_y] == 'E':
        print("🎉 You Win!")
        return True

    # Move player
    maze[x][y] = ' '
    maze[new_x][new_y] = 'P'
    return False


# Game loop
while True:
    print_maze()

    move_input = input("Move (W/A/S/D): ").lower()

    if move_input == 'w':
        game_over = move(-1, 0)
    elif move_input == 's':
        game_over = move(1, 0)
    elif move_input == 'a':
        game_over = move(0, -1)
    elif move_input == 'd':
        game_over = move(0, 1)
    else:
        print("Invalid input")
        continue

    if game_over:
        break