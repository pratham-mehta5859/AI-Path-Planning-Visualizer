
import heapq
import time

from astar import get_neighbors, reconstruct_path


def dijkstra(maze, start, goal):
    """
    Dijkstra's shortest path algorithm.

    Returns:
        path: Shortest path from start to goal.
        explored_order: Nodes explored.
        execution_time: Time taken.
    """

    start_time = time.perf_counter()

    rows, cols = maze.shape

    # Validate start and goal
    for node in (start, goal):

        if not (0 <= node[0] < rows and 0 <= node[1] < cols):
            raise ValueError("Start or goal is outside the maze.")

        if maze[node] == 1:
            raise ValueError("Start or goal cannot be an obstacle.")

    # Priority queue: (cost, node)
    open_heap = [(0, start)]

    # Actual distance from start
    distance = {start: 0}

    # Track previous nodes
    came_from = {}

    # Track explored nodes
    explored_order = []

    # Prevent repeated exploration
    closed = set()

    while open_heap:

        cost, current = heapq.heappop(open_heap)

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
            if new_cost < distance.get(neighbor, float("inf")):

                distance[neighbor] = new_cost

                came_from[neighbor] = current

                heapq.heappush(
                    open_heap,
                    (new_cost, neighbor)
                )

    # No path found
    execution_time = time.perf_counter() - start_time

    return None, explored_order, execution_time
