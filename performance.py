import os
import matplotlib.pyplot as plt

from maze_generator import generate_maze
from astar import astar
from dijkstra import dijkstra


def run_benchmarks():

    maze_sizes = [10, 20, 30, 50]
    density = 0.3
    number_of_mazes = 10

    algorithms = {
        "A*": astar,
        "Dijkstra": dijkstra
    }

    results = {
        name: {
            "time": [],
            "nodes": [],
            "path": []
        }
        for name in algorithms
    }

    print("\n========== PERFORMANCE BENCHMARKING ==========")

    for size in maze_sizes:

        print(f"\nTesting Maze Size: {size} x {size}")

        size_results = {
            name: {
                "time": [],
                "nodes": [],
                "path": []
            }
            for name in algorithms
        }

        for seed in range(number_of_mazes):

            maze = generate_maze(
                size=size,
                density=density,
                seed=seed
            )

            start = (0, 0)
            goal = (size - 1, size - 1)

            maze_results = {}

            # Run both algorithms on the same maze
            for name, algorithm in algorithms.items():

                path, explored, execution_time = algorithm(
                    maze, start, goal
                )

                maze_results[name] = {
                    "path": path,
                    "nodes": len(explored),
                    "time": execution_time * 1000
                }

            # Compare only when both algorithms find a path
            if all(
                maze_results[name]["path"] is not None
                for name in algorithms
            ):

                for name in algorithms:

                    data = maze_results[name]

                    size_results[name]["time"].append(data["time"])
                    size_results[name]["nodes"].append(data["nodes"])
                    size_results[name]["path"].append(
                        len(data["path"]) - 1
                    )

        # Calculate average results for this maze size
        for name in algorithms:

            if size_results[name]["time"]:

                results[name]["time"].append(
                    sum(size_results[name]["time"])
                    / len(size_results[name]["time"])
                )

                results[name]["nodes"].append(
                    sum(size_results[name]["nodes"])
                    / len(size_results[name]["nodes"])
                )

                results[name]["path"].append(
                    sum(size_results[name]["path"])
                    / len(size_results[name]["path"])
                )

            else:
                for metric in results[name]:
                    results[name][metric].append(0)

        print(
            "Mazes successfully solved:",
            len(size_results["A*"]["time"]),
            "/",
            number_of_mazes
        )

    return maze_sizes, results


def create_charts(maze_sizes, results):

    os.makedirs("screenshots", exist_ok=True)

    metrics = [
        ("time", "Average Execution Time (ms)",
         "Execution Time Comparison"),

        ("nodes", "Average Nodes Explored",
         "Nodes Explored Comparison"),

        ("path", "Average Path Length (Steps)",
         "Path Length Comparison")
    ]

    for metric, ylabel, title in metrics:

        x = range(len(maze_sizes))
        width = 0.35

        fig, ax = plt.subplots(figsize=(10, 6))

        ax.bar(
            [i - width / 2 for i in x],
            results["A*"][metric],
            width,
            label="A*"
        )

        ax.bar(
            [i + width / 2 for i in x],
            results["Dijkstra"][metric],
            width,
            label="Dijkstra"
        )

        ax.set_title(title, fontsize=14, fontweight="bold")
        ax.set_xlabel("Maze Size")
        ax.set_ylabel(ylabel)

        ax.set_xticks(list(x))
        ax.set_xticklabels(
            [f"{size} x {size}" for size in maze_sizes]
        )

        ax.legend()
        ax.grid(axis="y", linestyle="--", alpha=0.5)

        plt.tight_layout()

        filename = f"screenshots/{metric}_comparison.png"

        plt.savefig(filename, dpi=300)
        plt.show()
        plt.close()

        print("Chart saved:", filename)


if __name__ == "__main__":

    maze_sizes, results = run_benchmarks()

    create_charts(maze_sizes, results)

    print("\nBenchmarking Completed Successfully!")
