import random
from collections import deque

# Breadth-First Search to check if the target is reachable from the start
def is_reachable(N, M, start, target, walls):
    queue = deque([start])  # Queue for BFS
    visited = set([start])  # Set to track visited cells

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Movement: up, down, left, right

    while queue:
        x, y = queue.popleft()
        if (x, y) == target:
            return True  # Reached the target, so it's reachable

        for dx, dy in directions:
            nx, ny = x + dx, y + dy  # Next position
            if (0 <= nx < N and 0 <= ny < M             # Inside grid
                and (nx, ny) not in walls               # Not a wall
                and (nx, ny) not in visited):           # Not visited before
                visited.add((nx, ny))
                queue.append((nx, ny))

    return False  # Target not reachable

# Print the maze in a visual format to the terminal
def visualize_maze(N, M, start, target, walls):
    for i in range(N):
        row = ""
        for j in range(M):
            if (i, j) == start:
                row += "S"  # Start position
            elif (i, j) == target:
                row += "T"  # Target position
            elif (i, j) in walls:
                row += "#"  # Wall
            else:
                row += "."  # Free space
        print(row)
    print()

# Main function: generate the maze and save it to maze.txt
def generate_maze():
    # ===== User input for maze size and start/target positions =====
    N = int(input("Enter number of rows (N, min 2): "))
    M = int(input("Enter number of columns (M, min 2): "))

    if N < 2 or M < 2:
        print("Maze size must be at least 2x2.")
        return

    sx, sy = map(int, input("Enter start position (x y): ").split())
    tx, ty = map(int, input("Enter target position (x y): ").split())

    # ===== Check validity of input =====
    if not (0 <= sx < N and 0 <= sy < M):
        print("Invalid start position.")
        return
    if not (0 <= tx < N and 0 <= ty < M):
        print("Invalid target position.")
        return
    if (sx, sy) == (tx, ty):
        print("Start and target positions must not be the same.")
        return
    if abs(sx - tx) + abs(sy - ty) == 1:
        print("Start and target positions must not be adjacent.")
        return

    start = (sx, sy)
    target = (tx, ty)
    wall_ratio = 0.25  # Density of walls (25%)

    # ===== Repeat until a valid maze is generated =====
    while True:
        walls = set()
        for i in range(N):
            for j in range(M):
                if (i, j) in [start, target]:
                    continue  # Start and target positions cannot be walls
                if random.random() < wall_ratio:
                    walls.add((i, j))  # Add wall randomly

        if is_reachable(N, M, start, target, walls):
            break  # If the maze is solvable, exit the loop

    # ===== Write maze to maze.txt =====
    with open("maze.txt", "w") as f:
        f.write(f"{N} {M}\n")              # First line: maze size
        f.write(f"{sx} {sy}\n")            # Second line: start position
        f.write(f"{tx} {ty}\n")            # Third line: target position
        f.write("WALLS\n")                 # Fourth line: wall section header
        for x, y in sorted(walls):         # Remaining lines: wall coordinates
            f.write(f"{x} {y}\n")

    print("\nMaze generated successfully and saved to 'maze.txt':\n")

    # ===== Print the visualized maze =====
    visualize_maze(N, M, start, target, walls)

if __name__ == "__main__":
    generate_maze()
