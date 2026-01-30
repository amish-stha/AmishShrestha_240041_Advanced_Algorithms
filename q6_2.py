import heapq
import matplotlib.pyplot as plt

# -------------------------------------------------
# State Space Graph (Actual distances)
# -------------------------------------------------

# Graph representation:
# Each city (key) has a list of tuples as neighbors.
# Each tuple: (neighbor_city, distance_to_neighbor)
# This is the road network that the robot will traverse.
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

# -------------------------------------------------
# Heuristic Function (Estimated distance to goal)
# -------------------------------------------------

# Straight-line distance estimate from each city to the goal (Plock)
# Heuristic guides the A* algorithm to prioritize promising paths.
heuristic = {
    "Glogow": 300, "Leszno": 260, "Poznan": 230, "Bydgoszcz": 180,
    "Konin": 150, "Wloclawek": 55, "Plock": 0, "Warsaw": 130,
    "Lodz": 160, "Kalisz": 180, "Czestochowa": 200, "Katowice": 220,
    "Krakow": 250, "Kielce": 210, "Radom": 170, "Wroclaw": 280, "Opole": 240
}

# -------------------------------------------------
# A* Search Algorithm
# -------------------------------------------------

def a_star(graph, heuristic, start, goal):
    """
    Perform A* search from start to goal.
    f(n) = g(n) + h(n)
      g(n) = total cost from start to current node
      h(n) = estimated cost from current node to goal (heuristic)
    Returns the optimal path and total travel cost.
    """

    # Open list: priority queue (min-heap)
    # Each element: (f_score, g_score, current_node, path_so_far)
    open_list = [(heuristic[start], 0, start, [start])]

    # Closed set to avoid revisiting nodes
    closed = set()

    while open_list:
        # Pop node with lowest f(n)
        f, g, node, path = heapq.heappop(open_list)

        # Goal check
        if node == goal:
            return path, g

        # Skip if already visited
        if node in closed:
            continue

        closed.add(node)

        # Expand neighbors
        for neighbor, cost in graph[node]:
            if neighbor not in closed:
                new_g = g + cost  # Cost from start to neighbor
                new_f = new_g + heuristic[neighbor]  # f(n) = g + h
                heapq.heappush(open_list, (new_f, new_g, neighbor, path + [neighbor]))

    # If goal not reachable
    return None, float("inf")

# -------------------------------------------------
# Plotting Function
# -------------------------------------------------

def plot_graph(graph, path, heuristic, start, goal):
    """
    Visualize the network with:
      - edges (road distances),
      - nodes (cities),
      - heuristic values (h(n)),
      - A* path highlighted in green.
    Start node in blue, goal in red.
    """

    # Fixed positions for clarity
    positions = {
        "Glogow": (0, 3), "Leszno": (1, 3), "Poznan": (2, 4), "Bydgoszcz": (3, 5),
        "Wloclawek": (4, 5), "Plock": (5, 5), "Warsaw": (6, 4), "Radom": (6, 3),
        "Kielce": (6, 2), "Krakow": (6, 1), "Katowice": (4, 1), "Czestochowa": (4, 2),
        "Lodz": (4, 3), "Konin": (3, 3), "Kalisz": (2, 3), "Wroclaw": (1, 2),
        "Opole": (2, 1)
    }

    plt.figure(figsize=(13, 6))

    # Draw all edges and display distances
    for city in graph:
        for neigh, dist in graph[city]:
            x1, y1 = positions[city]
            x2, y2 = positions[neigh]
            plt.plot([x1, x2], [y1, y2], color="gray")  # Edge
            plt.text((x1+x2)/2, (y1+y2)/2, str(dist), fontsize=8)  # Distance label

    # Draw all nodes and heuristic values
    for city, (x, y) in positions.items():
        if city == start:
            plt.scatter(x, y, color="blue", s=350, label="Start")
        elif city == goal:
            plt.scatter(x, y, color="red", s=350, label="Goal")
        else:
            plt.scatter(x, y, color="black", s=200)

        plt.text(x, y+0.15, city, ha="center", fontsize=9)
        plt.text(x, y-0.2, f"h={heuristic[city]}", ha="center", fontsize=8, color="purple")

    # Highlight the optimal path in green
    for i in range(len(path)-1):
        x1, y1 = positions[path[i]]
        x2, y2 = positions[path[i+1]]
        plt.plot([x1, x2], [y1, y2], color="green", linewidth=3)

    plt.title("A* Search with Heuristic Values and Edge Distances")
    plt.axis("off")
    plt.legend()
    plt.show()

# -------------------------------------------------
# User Input
# -------------------------------------------------

# Display all available cities
print("Available cities:")
for city in graph:
    print("-", city)

# User enters start and goal
start = input("\nEnter start city: ")
goal = input("Enter goal city: ")

# Run A* algorithm
path, cost = a_star(graph, heuristic, start, goal)

# Display results
print("\nA* Optimal Path:")
print(" -> ".join(path))
print("Total Cost:", cost)

# Plot graph with A* path and heuristics
plot_graph(graph, path, heuristic, start, goal)
