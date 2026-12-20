import numpy as np

# initializing cell definitions
EMPTY = 0
WALL = 1


def generate_maze(size=20, density=0.3, seed=None):
    """
    Generate a random maze.

    size: Number of rows and columns.
    density: Probability of a cell becoming a wall.
    seed: Random seed for reproducible results.

    Returns:
        NumPy grid (0 = free, 1 = wall)
    """

    # random number generator
    rng = np.random.default_rng(seed)

    # generating random obstacles
    maze = (rng.random((size, size)) < density).astype(int)

    # Keeping start and goal positions free
    maze[0, 0] = EMPTY
    maze[size - 1, size - 1] = EMPTY

    return maze


if __name__ == "__main__":

    maze = generate_maze(size=5, density=0.3, seed=42)

    print("Generated Maze:")
    print(maze)

    print("\nMaze Dimensions:", maze.shape)
    print("Start:", maze[0, 0])
    print("Goal:", maze[-1, -1])