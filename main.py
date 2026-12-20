import random
from maze_generator import generate_maze
from visualizer import plot_path, animate_path
from astar import astar
from dijkstra import dijkstra


def main():

    # Maze configuration
    SIZE = 20
    DENSITY = 0.3
    
    start = (0, 0)
    goal = (SIZE - 1, SIZE - 1)

    while True:

        SEED = random.randint(0, 1000000)

        maze = generate_maze(
            size=SIZE,
            density=DENSITY,
            seed=SEED
        )

        test_path, _, _ = astar(maze, start, goal)

        if test_path is not None:
            break

    print("\nMaze Generated Successfully!")
    print("Random Seed:", SEED)
    print("Solvable Maze: Yes")


    results = {}

    # Run both algorithms
    algorithms = [
        ("A*", astar),
        ("Dijkstra", dijkstra)
    ]

    for name, algorithm in algorithms:

        path, explored, execution_time = algorithm(
            maze,
            start,
            goal
        )

        print(f"\n========== {name} RESULTS ==========")

        if path is None:

            print("No path found!")
            print("Nodes Explored:", len(explored))
            continue

        # Store performance results
        results[name] = {
            "path_length": len(path) - 1,
            "nodes_explored": len(explored),
            "execution_time": execution_time * 1000
        }

        print("Path Found!")
        print("Path Length:", len(path) - 1)
        print("Nodes Explored:", len(explored))
        print(
            "Execution Time:",
            round(execution_time * 1000, 4),
            "ms"
        )

        # Visualize path
        animate_path(
            maze,
            path,
            explored,
            start,
            goal,
            algorithm_name=name,
            interval=30
        )

    # Compare algorithms
    print("\n========== PERFORMANCE COMPARISON ==========")

    if len(results) == 2:

        print("\nAlgorithm     Path     Nodes     Time (ms)")

        for name, data in results.items():

            print(
                f"{name:<14}"
                f"{data['path_length']:<10}"
                f"{data['nodes_explored']:<10}"
                f"{data['execution_time']:.4f}"
            )

        # Verify shortest path lengths
        if results["A*"]["path_length"] == results["Dijkstra"]["path_length"]:
            print("\nBoth algorithms found equal path lengths!")
        else:
            print("\nWARNING: Path lengths are different!")

    else:

        print("Comparison unavailable: one or both algorithms found no path.")


if __name__ == "__main__":
    main()
