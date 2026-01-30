import matplotlib.pyplot as plt
from collections import deque

# ------------------------------------
# State Space (Weighted Graph)
# Diagram (a): Actual road distances
# ------------------------------------

# Graph represented as a dictionary:
# Each city (key) maps to a list of neighbors.
# Each neighbor is a tuple: (neighbor_city, distance_to_neighbor)
graph = {
    "Glogow": [("Leszno", 45), ("Wroclaw", 140)],
    "Leszno": [("Glogow", 45), ("Poznan", 90), ("Kalisz", 140), ("Wroclaw", 100)],
    "Poznan": [("Leszno", 90), ("Bydgoszcz", 140), ("Kalisz", 130)],
    "Bydgoszcz": [("Poznan", 140), ("Wloclawek", 110), ("Konin", 120)],
    "Konin": [("Bydgoszcz", 120), ("Lodz", 120)],
    "Wloclawek": [("Bydgoszcz", 110), ("Plock", 55)],
    "Plock": [("Wloclawek", 55), ("Warsaw", 130)],
    "Warsaw": [("Plock", 130), ("Lodz", 150), ("Radom", 105)],
    "Lodz": [("Warsaw", 150), ("Konin", 120), ("Kalisz", 120),
             ("Czestochowa", 128), ("Radom", 165), ("Krakow", 280)],
    "Kalisz": [("Leszno", 140), ("Poznan", 130), ("Lodz", 120), ("Czestochowa", 160)],
    "Czestochowa": [("Lodz", 128), ("Katowice", 80), ("Kalisz", 160)],
    "Katowice": [("Czestochowa", 80), ("Krakow", 85), ("Opole", 118)],
    "Krakow": [("Katowice", 85), ("Kielce", 120)],
    "Kielce": [("Krakow", 120), ("Radom", 82)],
    "Radom": [("Warsaw", 105), ("Lodz", 165), ("Kielce", 82)],
    "Wroclaw": [("Glogow", 140), ("Opole", 100), ("Leszno", 100)],
    "Opole": [("Wroclaw", 100), ("Katowice", 118)]
}

# ------------------------------------
# Breadth First Search (BFS) Algorithm
# ------------------------------------

def bfs(start, goal):
    """
    Perform BFS to find a path from start to goal.
    BFS uses a queue (FIFO) to explore nodes level by level,
    ensuring the shortest path in terms of number of steps (edges).
    """

    # Open list implemented as a queue
    # Each element is a tuple: (current_city, path_taken_so_far)
    open_queue = deque([(start, [start])])

    # Closed list stores visited cities to prevent revisiting
    closed = []

    while open_queue:
        # Dequeue the first city in the queue (FIFO behavior)
        current, path = open_queue.popleft()

        # Skip if city already visited
        if current in closed:
            continue

        # Mark current city as visited
        closed.append(current)

        # Check if goal city is reached
        if current == goal:
            print("\nBFS Path Found (Shortest in number of steps):")
            print(" -> ".join(path))
            print("\nClosed List (Visited Order):")
            print(closed)
            return path, closed

        # Expand neighbors
        # BFS ignores distances; all neighbors are added to the queue
        for neighbor, distance in graph[current]:
            if neighbor not in closed:
                open_queue.append((neighbor, path + [neighbor]))

    # If queue empties and goal not found
    print("No path found.")
    return None, closed


# ------------------------------------
# Graph Plotting Function
# ------------------------------------

def plot_graph(graph, path, start, goal):
    """
    Visualize the graph, edge distances, and the BFS path.
    Start city in blue, goal city in red, BFS path highlighted in green.
    """

    # Fixed coordinates for each city for clear visualization
    positions = {
        "Glogow": (0, 3), "Leszno": (1, 3), "Poznan": (2, 4),
        "Bydgoszcz": (3, 5), "Wloclawek": (4, 5), "Plock": (5, 5),
        "Warsaw": (6, 4), "Radom": (6, 3), "Kielce": (6, 2),
        "Krakow": (6, 1), "Katowice": (4, 1), "Czestochowa": (4, 2),
        "Lodz": (4, 3), "Konin": (3, 3), "Kalisz": (2, 3),
        "Wroclaw": (1, 2), "Opole": (2, 1)
    }

    plt.figure(figsize=(13, 6))

    # Draw all edges with distances
    for city in graph:
        for neighbor, dist in graph[city]:
            x1, y1 = positions[city]
            x2, y2 = positions[neighbor]

            # Draw gray line for the edge
            plt.plot([x1, x2], [y1, y2], color="gray", linewidth=1)

            # Label distance at midpoint of edge
            mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
            plt.text(mid_x, mid_y, str(dist), fontsize=9, color="purple")

    # Draw all cities (nodes)
    for city, (x, y) in positions.items():
        if city == start:
            plt.scatter(x, y, color="blue", s=350, label="Start")  # Start node
        elif city == goal:
            plt.scatter(x, y, color="red", s=350, label="Goal")   # Goal node
        else:
            plt.scatter(x, y, color="black", s=200)               # Other nodes

        # Display city name above node
        plt.text(x, y + 0.1, city, ha="center")

    # Highlight the BFS path in green
    if path:
        for i in range(len(path) - 1):
            x1, y1 = positions[path[i]]
            x2, y2 = positions[path[i + 1]]
            plt.plot([x1, x2], [y1, y2], color="green", linewidth=3)

    plt.title("Breadth First Search (BFS) with Distances")
    plt.axis("off")
    plt.legend()
    plt.show()


# ------------------------------------
# User Input & Execution
# ------------------------------------

# Display available cities for user convenience
print("Available cities:")
for city in graph:
    print("-", city)

# Take user input for start and goal
start_city = input("\nEnter start city: ")
goal_city = input("Enter goal city: ")

# Run BFS algorithm
path, closed = bfs(start_city, goal_city)

# If BFS finds a path, plot the graph and path
if path:
    plot_graph(graph, path, start_city, goal_city)
