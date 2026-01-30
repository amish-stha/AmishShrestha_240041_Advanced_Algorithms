# ==========================
# Traveling Salesperson Problem (TSP) using Simulated Annealing
# This program finds a near-optimal tour visiting all cities exactly once
# using a probabilistic optimization technique.
# ==========================

import random
import math
import matplotlib.pyplot as plt

# --------------------------
# Step 1: User input for number of cities
# --------------------------
# The user specifies how many cities are in the TSP instance.
# A minimum of 2 cities is required to form a valid tour.
while True:
    try:
        N = int(input("Enter number of cities (recommended 20-50): "))
        if N < 2:
            print("Number of cities must be at least 2.")
        else:
            break
    except ValueError:
        print("Please enter a valid integer.")

# --------------------------
# Step 2: Generate random cities
# --------------------------
# Each city is represented by a pair of (x, y) coordinates.
# Coordinates are randomly generated between 0 and 1000.
cities = [(random.uniform(0, 1000), random.uniform(0, 1000)) for _ in range(N)]
print(f"\nGenerated {N} random cities.")

# --------------------------
# Step 3: Distance functions
# --------------------------
def distance(city1, city2):
    """
    Compute Euclidean distance between two cities.
    """
    x1, y1 = city1
    x2, y2 = city2
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

def total_distance(tour, cities):
    """
    Compute the total length of a tour.
    The tour is circular, so the last city connects back to the first.
    """
    dist = 0
    for i in range(len(tour)):
        dist += distance(cities[tour[i]], cities[tour[(i+1)%len(tour)]])
    return dist

# --------------------------
# Step 4: Neighborhood moves
# --------------------------
# These functions generate neighboring solutions for Simulated Annealing.

def two_opt(tour):
    """
    Perform a 2-opt move.
    A random segment of the tour is selected and reversed.
    This helps remove crossing paths and reduce distance.
    """
    new_tour = tour.copy()
    i, j = sorted(random.sample(range(len(tour)), 2))
    new_tour[i:j+1] = reversed(new_tour[i:j+1])
    return new_tour

def swap_cities(tour):
    """
    Perform a swap move.
    Two random cities in the tour are swapped.
    This introduces diversity into the search.
    """
    new_tour = tour.copy()
    i, j = random.sample(range(len(tour)), 2)
    new_tour[i], new_tour[j] = new_tour[j], new_tour[i]
    return new_tour

# --------------------------
# Step 5: Simulated Annealing algorithm
# --------------------------
def simulated_annealing(cities, T_initial=1000, alpha=0.995, beta=0.1,
                        max_iter=10000, T_min=1e-4, cooling='exponential'):
    """
    Simulated Annealing algorithm for solving TSP.

    Parameters:
    - T_initial: initial temperature
    - alpha: cooling rate for exponential cooling
    - beta: decrement for linear cooling
    - max_iter: maximum number of iterations
    - T_min: minimum temperature to stop the algorithm
    - cooling: type of cooling schedule ('exponential' or 'linear')
    """

    # Initial tour: visit cities in their original order
    current_tour = list(range(len(cities)))
    best_tour = current_tour.copy()

    # Compute initial tour distance
    current_distance = total_distance(current_tour, cities)
    best_distance = current_distance

    # Initialize temperature
    T = T_initial

    for k in range(1, max_iter+1):

        # Randomly select a neighborhood operation
        if random.random() < 0.5:
            new_tour = two_opt(current_tour)
        else:
            new_tour = swap_cities(current_tour)

        # Compute distance of the new tour
        new_distance = total_distance(new_tour, cities)
        delta = new_distance - current_distance

        # Acceptance criterion:
        # - Always accept better solutions
        # - Accept worse solutions with a probability depending on temperature
        if delta < 0 or random.random() < math.exp(-delta / T):
            current_tour = new_tour
            current_distance = new_distance

        # Update best solution found so far
        if current_distance < best_distance:
            best_tour = current_tour
            best_distance = current_distance

        # Apply cooling schedule
        if cooling == 'exponential':
            T *= alpha
        elif cooling == 'linear':
            T -= beta
            T = max(T, T_min)

        # Stop if temperature becomes too small
        if T < T_min:
            break

    return best_tour, best_distance

# --------------------------
# Step 6: Execute the algorithm
# --------------------------
# Allow user to choose the cooling strategy
while True:
    cooling_choice = input("Choose cooling schedule ('exponential' or 'linear'): ").strip().lower()
    if cooling_choice in ['exponential', 'linear']:
        break
    print("Please enter 'exponential' or 'linear'.")

# Run Simulated Annealing
best_tour, best_distance = simulated_annealing(cities, cooling=cooling_choice)

# Display results
print("\nBest tour found:")
print(best_tour)
print(f"Minimum total distance: {best_distance:.5f}")

# --------------------------
# Step 7: Visualization
# --------------------------
# Plot the cities and the final tour for visual understanding
plt.figure(figsize=(8,6))

# Plot tour path including return to start city
x = [cities[i][0] for i in best_tour + [best_tour[0]]]
y = [cities[i][1] for i in best_tour + [best_tour[0]]]
plt.plot(x, y, 'o-', color='blue')

# Label each city with its index
for idx, (xi, yi) in enumerate(cities):
    plt.text(xi+5, yi+5, str(idx), fontsize=9)

plt.title("TSP Tour using Simulated Annealing")
plt.xlabel("X coordinate")
plt.ylabel("Y coordinate")
plt.show()
