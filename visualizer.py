import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, Slider

def plot_path(maze, path, explored_order, start, goal,
              title="Path Planning Visualization",
              algorithm_name="Path"):

    # Create figure
    fig, ax = plt.subplots(figsize=(9, 9))

    # Display maze
    ax.imshow(maze, cmap="Greys", origin="upper")

    # Display explored nodes
    if explored_order:
        ys, xs = zip(*explored_order)
        ax.scatter(
            xs, ys,
            color="deepskyblue",
            s=25,
            label="Explored Nodes"
        )

    # Display final path
    if path:
        ys, xs = zip(*path)
        ax.plot(
            xs, ys,
            color="yellow",
            linewidth=3,
            label=f"{algorithm_name} Path ({len(path)-1} steps)"
        )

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

    # Dynamic title
    ax.set_title(title, fontsize=14, fontweight="bold")

    # Grid coordinates
    ax.set_xticks(range(maze.shape[1]))
    ax.set_yticks(range(maze.shape[0]))

    # Grid lines
    ax.grid(True, color="gray", linewidth=0.5)

    # Legend
    ax.legend(loc="upper right")

    plt.tight_layout()
    plt.show()





def animate_path(maze, path, explored_order, start, goal,
                 algorithm_name="A*", interval=50):

    fig, ax = plt.subplots(figsize=(10, 9))
    plt.subplots_adjust(bottom=0.22)

    ax.imshow(maze, cmap="Greys", origin="upper")

    ax.plot(start[1], start[0], "go",
            markersize=12, label="Robot Start")

    ax.plot(goal[1], goal[0], "r*",
            markersize=16, label="Destination")

    explored_scatter = ax.scatter(
        [], [], color="deepskyblue",
        s=25, label="Explored Nodes"
    )

    robot_marker, = ax.plot(
        [], [], "o", color="orange",
        markersize=10, markeredgecolor="black",
        label="Current Position"
    )

    path_line, = ax.plot(
        [], [], color="yellow",
        linewidth=3, label="Final Path"
    )

    status_text = ax.text(
        0.02, 0.98, "",
        transform=ax.transAxes,
        verticalalignment="top",
        fontsize=11,
        bbox=dict(facecolor="white", alpha=0.8)
    )

    ax.set_title(
        f"{algorithm_name} - Searching...",
        fontsize=14, fontweight="bold"
    )

    ax.set_xticks(range(maze.shape[1]))
    ax.set_yticks(range(maze.shape[0]))
    ax.grid(True, color="gray", linewidth=0.5)
    ax.legend(loc="upper right")

    total_frames = max(len(explored_order), 1)
    current_frame = [0]
    paused = [False]

    def update(frame):

        current_frame[0] = frame

        if explored_order:
            current_nodes = explored_order[:frame + 1]
            ys, xs = zip(*current_nodes)

            explored_scatter.set_offsets(list(zip(xs, ys)))

            current_node = explored_order[frame]

            robot_marker.set_data(
                [current_node[1]], [current_node[0]]
            )

            status_text.set_text(
                f"Explored Nodes: {frame + 1}"
                f"\nTotal Nodes: {len(explored_order)}"
            )

        if frame == total_frames - 1:

            if path:
                ys, xs = zip(*path)
                path_line.set_data(xs, ys)

                ax.set_title(
                    f"{algorithm_name} - Path Found!"
                )

                status_text.set_text(
                    f"Explored Nodes: {len(explored_order)}"
                    f"\nPath Length: {len(path)-1} steps"
                    f"\nStatus: Path Found"
                )
            else:
                ax.set_title(
                    f"{algorithm_name} - No Path Found!"
                )
                status_text.set_text("Status: No Path Found")

        return explored_scatter, robot_marker, path_line, status_text

    animation = FuncAnimation(
        fig, update,
        frames=total_frames,
        interval=interval,
        blit=False,
        repeat=False
    )

    # Pause / Resume button
    button_ax = plt.axes([0.15, 0.07, 0.18, 0.06])
    pause_button = Button(button_ax, "Pause")

    def toggle_pause(event):

        if paused[0]:
            animation.event_source.start()
            pause_button.label.set_text("Pause")
        else:
            animation.event_source.stop()
            pause_button.label.set_text("Resume")

        paused[0] = not paused[0]

    pause_button.on_clicked(toggle_pause)

    # Speed slider
    slider_ax = plt.axes([0.48, 0.08, 0.38, 0.04])

    speed_slider = Slider(
        slider_ax,
        "Speed (ms)",
        10, 200,
        valinit=interval,
        valstep=10
    )

    def change_speed(value):

        new_interval = int(value)

        animation.event_source.interval = new_interval

        speed_label = (
            "Very Fast" if new_interval <= 30 else
            "Fast" if new_interval <= 60 else
            "Normal" if new_interval <= 100 else
            "Slow" if new_interval <= 150 else
            "Very Slow"
        )

        ax.set_title(
            f"{algorithm_name} - Speed: {speed_label} ({new_interval} ms)"
        )

        fig.canvas.draw_idle()

        speed_slider.on_changed(change_speed)

    # Restart button
    restart_ax = plt.axes([0.15, 0.01, 0.18, 0.05])
    restart_button = Button(restart_ax, "Restart")

    def restart_animation(event):

        animation.event_source.stop()
        animation.frame_seq = animation.new_frame_seq()
        update(0)
        animation.event_source.start()

    restart_button.on_clicked(restart_animation)

    plt.show()

    return animation


