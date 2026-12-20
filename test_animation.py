from maze_generator import generate_maze
from astar import astar
from visualizer import animate_path

SIZE = 20

maze = generate_maze(
    size=SIZE,
    density=0.3,
    seed=42
)

start = (0, 0)
goal = (SIZE - 1, SIZE - 1)

path, explored, execution_time = astar(
    maze, start, goal
)

if path is not None:

    animation = animate_path(
        maze,
        path,
        explored,
        start,
        goal,
        algorithm_name="A*",
        interval=50
    )

else:
    print("No path found!")
