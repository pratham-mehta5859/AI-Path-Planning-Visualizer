import heapq
import time


def heuristic(node, goal):
    """
    Calculate Manhattan distance between two nodes.
    """
    return abs(node[0] - goal[0]) + abs(node[1] - goal[1])


def get_neighbors(node, maze):
    """
    Return valid neighboring cells.
    Robot can move in four directions.
    """

    rows, cols = maze.shape

    directions = [
        (1, 0),   # Down
        (-1, 0),  # Up
        (0, 1),   # Right
        (0, -1)   # Left
    ]

    neighbors = []

    for dr, dc in directions:

        new_row = node[0] + dr
        new_col = node[1] + dc

        # Check grid boundaries
        if 0 <= new_row < rows and 0 <= new_col < cols:

            # Check whether cell is free
            if maze[new_row, new_col] == 0:

                neighbors.append((new_row, new_col))

    return neighbors


def reconstruct_path(came_from, current):
    """
    Reconstruct the shortest path from start to goal.
    """

    path = [current]

    while current in came_from:

        current = came_from[current]
        path.append(current)

    return path[::-1]


def astar(maze, start, goal):
    """
    A* pathfinding algorithm.

    Returns:
        path: Shortest path from start to goal.
        explored_order: Nodes explored by the algorithm.
        execution_time: Time taken to find the path.
    """

    start_time = time.perf_counter()

    rows, cols = maze.shape

    # Validate start and goal
    for node in (start, goal):

        if not (0 <= node[0] < rows and 0 <= node[1] < cols):
            raise ValueError("Start or goal is outside the maze.")

        if maze[node] == 1:
            raise ValueError("Start or goal cannot be an obstacle.")

    # Priority queue: (f_score, g_score, node)
    open_heap = []

    heapq.heappush(
        open_heap,
        (heuristic(start, goal), 0, start)
    )

    # Actual cost from start
    g_score = {start: 0}

    # Track previous nodes
    came_from = {}

    # Track explored nodes
    explored_order = []

    # Prevent repeated exploration
    closed = set()

    while open_heap:

        f_score, cost, current = heapq.heappop(open_heap)

        # Skip already explored nodes
        if current in closed:
            continue

        closed.add(current)
        explored_order.append(current)

        # Check whether goal is reached
        if current == goal:

            path = reconstruct_path(came_from, current)

            execution_time = time.perf_counter() - start_time

            return path, explored_order, execution_time

        # Explore neighboring cells
        for neighbor in get_neighbors(current, maze):

            if neighbor in closed:
                continue

            new_cost = cost + 1

            # Update if a better route is found
            if new_cost < g_score.get(neighbor, float("inf")):

                g_score[neighbor] = new_cost

                came_from[neighbor] = current

                f = new_cost + heuristic(neighbor, goal)

                heapq.heappush(
                    open_heap,
                    (f, new_cost, neighbor)
                )

    # No path found
    execution_time = time.perf_counter() - start_time

    return None, explored_order, execution_time
