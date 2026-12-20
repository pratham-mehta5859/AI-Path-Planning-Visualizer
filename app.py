import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import random
import time
import csv
import io

from maze_generator import generate_maze
from astar import astar
from dijkstra import dijkstra


# ---------------- MAZE VISUALIZATION ----------------

def display_maze(maze):

    fig, ax = plt.subplots(figsize=(8, 8))

    # Display maze: white = empty, black = obstacle
    ax.imshow(
        maze,
        cmap="Greys",
        origin="upper"
    )

    rows, cols = maze.shape

    start = (0, 0)
    goal = (rows - 1, cols - 1)

    # Start position
    ax.plot(
        start[1], start[0],
        "go",
        markersize=12,
        label="Robot Start"
    )

    # Goal position
    ax.plot(
        goal[1], goal[0],
        "r*",
        markersize=16,
        label="Destination"
    )

    # Grid
    ax.set_xticks(range(cols))
    ax.set_yticks(range(rows))

    ax.grid(
        True,
        color="gray",
        linewidth=0.5
    )

    ax.set_title(
        "Robot Navigation Environment",
        fontsize=14,
        fontweight="bold"
    )

    ax.legend(loc="upper right")

    plt.tight_layout()

    return fig


# ---------------- PAGE CONFIGURATION ----------------

def display_result(maze, path, explored_order, algorithm_name):

    fig, ax = plt.subplots(figsize=(8, 8))

    ax.imshow(maze, cmap="Greys", origin="upper")

    # Display explored nodes
    if explored_order:
        explored_rows = [node[0] for node in explored_order]
        explored_cols = [node[1] for node in explored_order]

        ax.scatter(
            explored_cols,
            explored_rows,
            color="deepskyblue",
            s=15,
            label="Explored Nodes"
        )

    # Display final path
    if path:
        path_rows = [node[0] for node in path]
        path_cols = [node[1] for node in path]

        ax.plot(
            path_cols,
            path_rows,
            color="yellow",
            linewidth=3,
            label="Final Path"
        )

    # Start and goal
    ax.plot(0, 0, "go", markersize=12, label="Start")
    ax.plot(
        maze.shape[1] - 1,
        maze.shape[0] - 1,
        "r*",
        markersize=16,
        label="Goal"
    )

    ax.set_title(f"{algorithm_name} Pathfinding Result")
    ax.legend(loc="upper right")

    plt.tight_layout()

    return fig



def animate_result(
    maze,
    path,
    explored_order,
    algorithm_name,
    speed
):

    fig, ax = plt.subplots(figsize=(8, 8))

    ax.imshow(maze, cmap="Greys", origin="upper")

    # Explored nodes
    explored_scatter = ax.scatter(
        [],
        [],
        color="deepskyblue",
        s=15,
        label="Explored Nodes"
    )

    # Final path
    path_line, = ax.plot(
        [],
        [],
        color="yellow",
        linewidth=3,
        label="Final Path"
    )

    # Start and goal
    ax.plot(0, 0, "go", markersize=12, label="Start")

    ax.plot(
        maze.shape[1] - 1,
        maze.shape[0] - 1,
        "r*",
        markersize=16,
        label="Goal"
    )

    # Moving robot
    robot, = ax.plot(
        [],
        [],
        marker="o",
        color="orange",
        markersize=12,
        label="Robot"
    )

    ax.set_title(f"{algorithm_name} - Exploring Maze")
    ax.legend(loc="upper right")

    plt.tight_layout()

    # Streamlit placeholders
    canvas = st.empty()
    status = st.empty()

    # Animate explored nodes
    if explored_order:

        step = max(1, len(explored_order) // 100)

        for i in range(0, len(explored_order), step):

            current_nodes = explored_order[:i + step]

            rows = [node[0] for node in current_nodes]
            cols = [node[1] for node in current_nodes]

            explored_scatter.set_offsets(
                np.column_stack((cols, rows))
            )

            status.caption(
                f"{algorithm_name}: Exploring "
                f"{min(i + step, len(explored_order))} "
                f"/ {len(explored_order)} nodes"
            )

            canvas.pyplot(fig, clear_figure=False)

            time.sleep(speed / 1000)

    # Animate final path and robot
    if path:

        ax.set_title(f"{algorithm_name} - Robot Moving")

        step = max(1, len(path) // 60)

        for i in range(0, len(path), step):

            current_path = path[:i + step]

            rows = [node[0] for node in current_path]
            cols = [node[1] for node in current_path]

            path_line.set_data(cols, rows)

            # Move robot to current position
            row, col = path[min(i + step - 1, len(path) - 1)]

            robot.set_data([col], [row])

            status.caption(
                f"{algorithm_name}: Robot moving "
                f"({min(i + step, len(path))}/{len(path)})"
            )

            canvas.pyplot(fig, clear_figure=False)

            time.sleep(speed / 1000)

    status.success(f"{algorithm_name}: Pathfinding completed!")

    plt.close(fig)



st.set_page_config(
    page_title="AI Path Planning Visualizer",
    page_icon="🤖",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main-title {
    font-size: 38px;
    font-weight: bold;
    text-align: center;
    color: #00A6FB;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 16px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">AI PATH PLANNING VISUALIZER</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Intelligent Robot Navigation Using A* and Dijkstra Algorithms</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- SIDEBAR ----------------

st.sidebar.title("⚙️ Configuration")

algorithm = st.sidebar.selectbox(
    "Select Algorithm",
    ["A*", "Dijkstra", "Compare Both"]
)

maze_size = st.sidebar.slider(
    "Maze Size",
    min_value=10,
    max_value=50,
    value=20,
    step=5
)

density = st.sidebar.slider(
    "Obstacle Density",
    min_value=0.1,
    max_value=0.4,
    value=0.3,
    step=0.05
)

animation_speed = st.sidebar.slider(
    "Animation Speed (ms)",
    min_value=10,
    max_value=200,
    value=50,
    step=10
)

st.sidebar.divider()

generate_button = st.sidebar.button(
    "Generate New Maze",
    use_container_width=True
)

start_button = st.sidebar.button(
    "Start Pathfinding",
    use_container_width=True
)


# ---------------- MAZE GENERATION ----------------

if "maze" not in st.session_state or generate_button:

    attempts = 0
    max_attempts = 200

    while attempts < max_attempts:

        seed = random.randint(0, 1000000)

        maze = generate_maze(
            size=maze_size,
            density=density,
            seed=seed
        )

        start = (0, 0)
        goal = (maze_size - 1, maze_size - 1)

        path, explored, execution_time = astar(
            maze, start, goal
        )

        if path is not None:
            break

        attempts += 1

    if path is not None:

        st.session_state.maze = maze
        st.session_state.seed = seed

        st.session_state.maze_settings = {
            "size": maze_size,
            "density": density
        }

        st.session_state.results = None

        st.session_state.maze_solvable = True

    else:

        st.session_state.maze_solvable = False

        st.error(
            "Could not generate a solvable maze. "
            "Try reducing obstacle density."
        )

    

# ---------------- PATHFINDING EXECUTION ----------------

if start_button:

    maze = st.session_state.maze

    start = (0, 0)
    goal = (maze.shape[0] - 1, maze.shape[1] - 1)

    results = {}

    if algorithm == "A*":

        path, explored, execution_time = astar(
            maze, start, goal
        )

        results["A*"] = {
            "path": path,
            "explored": explored,
            "time": execution_time
        }

    elif algorithm == "Dijkstra":

        path, explored, execution_time = dijkstra(
            maze, start, goal
        )

        results["Dijkstra"] = {
            "path": path,
            "explored": explored,
            "time": execution_time
        }

    elif algorithm == "Compare Both":

        path_a, explored_a, time_a = astar(
            maze, start, goal
        )

        path_d, explored_d, time_d = dijkstra(
            maze, start, goal
        )

        results["A*"] = {
            "path": path_a,
            "explored": explored_a,
            "time": time_a
        }

        results["Dijkstra"] = {
            "path": path_d,
            "explored": explored_d,
            "time": time_d
        }

    st.session_state.results = results
    
    st.session_state.animate_now = True



# ---------------- MAIN LAYOUT ----------------

left, right = st.columns([2, 1])

with left:

    st.subheader("🗺️ Maze Environment")

    maze = st.session_state.maze

    fig = display_maze(maze)

    st.pyplot(fig)
    plt.close(fig)

with right:

    st.subheader("📊 Maze Information")

    st.metric(
        "Maze Dimensions",
        f"{maze.shape[0]} × {maze.shape[1]}"
    )

    st.metric(
        "Random Seed",
        st.session_state.seed
    )

    st.metric(
        "Obstacle Density",
        f"{st.session_state.maze_settings['density'] * 100:.0f}%"
    )

    st.success("Maze Generated Successfully!")

    st.caption(
        "Green = Start | Red = Destination | Black = Obstacles"
    )

st.divider()


# ---------------- PERFORMANCE ANALYSIS ----------------

st.subheader("📈 Performance Analysis")

if (
    "results" in st.session_state
    and st.session_state.results
):

    results = st.session_state.results

    for name, result in results.items():

        st.markdown(f"### {name}")

        path = result["path"]
        explored = result["explored"]
        execution_time = result["time"]

        if path is None:

            st.error(f"{name}: No valid path found!")

            continue

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Path Length",
            len(path) - 1
        )

        col2.metric(
            "Nodes Explored",
            len(explored)
        )

        col3.metric(
            "Execution Time",
            f"{execution_time:.4f} ms"
        )

        
        if st.session_state.get("animate_now", False):

            animate_result(
                st.session_state.maze,
                path,
                explored,
                name,
                animation_speed
            )

        else:

            fig = display_result(
                st.session_state.maze,
                path,
                explored,
                name
            )

            st.pyplot(fig)

            plt.close(fig)

        
    st.session_state.animate_now = False
    
    
else:

    st.info(
        "Click Start Pathfinding to calculate and visualize the path."
    )



# A* vs Dijkstra Comparison Dashboard

st.divider()

st.header("📊 A* vs Dijkstra Comparison")

if (
    "results" in st.session_state
    and st.session_state.results
    and "A*" in st.session_state.results
    and "Dijkstra" in st.session_state.results
):

    astar_result = st.session_state.results["A*"]
    dijkstra_result = st.session_state.results["Dijkstra"]

    if (
        astar_result["path"] is not None
        and dijkstra_result["path"] is not None
    ):

        # Extract performance values
        algorithms = ["A*", "Dijkstra"]

        times = [
            astar_result["time"],
            dijkstra_result["time"]
        ]

        nodes = [
            len(astar_result["explored"]),
            len(dijkstra_result["explored"])
        ]

        path_lengths = [
            len(astar_result["path"]) - 1,
            len(dijkstra_result["path"]) - 1
        ]

        # Comparison charts
        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Execution Time")

            fig, ax = plt.subplots()

            ax.bar(algorithms, times)

            ax.set_ylabel("Time (ms)")
            ax.set_title("Execution Time Comparison")

            st.pyplot(fig)
            plt.close(fig)

        with col2:

            st.subheader("Nodes Explored")

            fig, ax = plt.subplots()

            ax.bar(algorithms, nodes)

            ax.set_ylabel("Number of Nodes")
            ax.set_title("Nodes Explored Comparison")

            st.pyplot(fig)
            plt.close(fig)

        # Path length chart
        st.subheader("Path Length Comparison")

        fig, ax = plt.subplots()

        ax.bar(algorithms, path_lengths)

        ax.set_ylabel("Path Length")
        ax.set_title("Path Length Comparison")

        st.pyplot(fig)
        plt.close(fig)

        # Performance summary
        st.subheader("Performance Summary")

        if nodes[0] < nodes[1]:
            st.success(
                "A* explored fewer nodes than Dijkstra."
            )
        elif nodes[0] > nodes[1]:
            st.info(
                "Dijkstra explored fewer nodes in this maze."
            )
        else:
            st.info(
                "Both algorithms explored the same number of nodes."
            )

        if path_lengths[0] == path_lengths[1]:
            st.success(
                "Both algorithms found paths of equal length."
            )
        else:
            st.warning(
                "The algorithms found paths of different lengths."
            )

    else:
        st.warning(
            "Both algorithms must find a valid path for comparison."
        )

else:
    st.info(
        "Select 'Compare Both' and start pathfinding to view the comparison dashboard."
    )


# Download Experiment Results

st.divider()

st.header("📥 Export Experiment Results")

if (
    "results" in st.session_state
    and st.session_state.results
):

    results = st.session_state.results

    # Create CSV in memory
    output = io.StringIO()

    writer = csv.writer(output)

    # CSV headings
    writer.writerow([
        "Algorithm",
        "Maze Size",
        "Random Seed",
        "Obstacle Density",
        "Path Length",
        "Nodes Explored",
        "Execution Time (ms)"
    ])

    # Add algorithm results
    for name, result in results.items():

        path = result["path"]
        explored = result["explored"]
        execution_time = result["time"]

        writer.writerow([
            name,
            f"{st.session_state.maze.shape[0]}x{st.session_state.maze.shape[1]}",
            st.session_state.seed,
            st.session_state.maze_settings["density"],
            len(path) - 1 if path else "No path",
            len(explored),
            execution_time
        ])

    csv_data = output.getvalue()

    st.download_button(
        label="⬇️ Download Results (CSV)",
        data=csv_data,
        file_name="pathfinding_results.csv",
        mime="text/csv"
    )

else:

    st.info("Run a pathfinding algorithm before exporting results.")
