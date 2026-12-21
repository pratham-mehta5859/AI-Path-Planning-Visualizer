# AI Path Planning Visualizer

A Python-based path planning application that visualizes and compares classical Artificial Intelligence search algorithms — A* and Dijkstra — in randomly generated grid environments.

The project demonstrates how search algorithms explore a maze, calculate optimal paths, and differ in computational performance.

## Features

- **Random Maze Generation:** Generate grid-based mazes with configurable dimensions and obstacle density.
- **A* Search Algorithm:** Find paths using the Manhattan distance heuristic.
- **Dijkstra's Algorithm:** Find shortest paths using uniform-cost search.
- **Path Visualization:** Visualize explored nodes and the final calculated path.
- **Animation:** Watch the pathfinding process and robot movement.
- **Performance Comparison:** Compare execution time, explored nodes, and path length.
- **Interactive Streamlit Interface:** Configure and run pathfinding experiments.
- **CSV Export:** Download experiment results for further analysis.

## Technologies Used

- Python
- NumPy
- Matplotlib
- Streamlit
- Heap-based Priority Queue (`heapq`)

## Project Structure

AI-Path-Planning-Visualizer/
    -app.py
    -main.py
    -astar.py
    -dijkstra.py
    -maze_generator.py
    -visualizer.py
    -performance.py
    -test_animation.py
    -requirements.txt
    -.gitignore
    -screenshots
    ```
        nodes_comparison.png
        path_comparison.png
        time_comparison.png
    ```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/pratham-mehta5859/AI-Path-Planning-Visualizer.git
```

### 2. Navigate to the project directory

```bash
cd AI-Path-Planning-Visualizer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Launch the interactive Streamlit application:

```bash
streamlit run app.py
```

Alternatively, run the Python-based visualization:

```bash
python main.py
```

## Performance Analysis

The project compares A* and Dijkstra using:

| Metric         | Description                                           |
|----------------|-------------------------------------------------------|
| Execution Time | Time taken by the algorithm to find a path            |
| Nodes Explored | Number of nodes visited during the search             |
| Path Length    | Number of movements required to reach the destination |

### Performance Charts

**Nodes Explored**

![Nodes Comparison](screenshots/nodes_comparison.png)

**Path Length**

![Path Comparison](screenshots/path_comparison.png)

**Execution Time**

![Time Comparison](screenshots/time_comparison.png)

## Algorithms

### A* Search

A* uses the following evaluation function:

`f(n) = g(n) + h(n)`

Where:
- `g(n)` = Actual cost from the starting node.
- `h(n)` = Estimated cost from the current node to the goal.

The project uses Manhattan distance as its heuristic.

### Dijkstra's Algorithm

Dijkstra finds shortest paths by expanding nodes according to their accumulated path cost, without using a heuristic.

Both algorithms operate on the same grid environment using four-directional movement.

## Project Status

**Version:** 1.0

**Status:** Completed — Initial Release

Future development may include interactive human-controlled navigation and competitive maze challenges in a separate project.

## Author

**Pratham Mehta**

BE — Robotics and Automation Engineering

Government Engineering College, Gandhinagar

GitHub: [@pratham-mehta5859](https://github.com/pratham-mehta5859)

---

*This project demonstrates classical AI search and path planning techniques. It does not currently use machine learning or generative AI.*
