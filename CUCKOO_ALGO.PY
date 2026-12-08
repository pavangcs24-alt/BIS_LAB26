print("Pavan G - 1BM24CS200")

import numpy as np
import random

# Waste collection locations
locations = {
    0: (0, 0),   # Waste collection depot
    1: (2, 3),
    2: (5, 4),
    3: (6, 1),
    4: (3, 7),
    5: (8, 5)
}

n = len(locations)
num_nests = 10
max_iter = 48
pa = 0.25  # Probability of abandoning nests

# Calculate Euclidean distance
def distance(a, b):
    x1, y1 = locations[a]
    x2, y2 = locations[b]

    return np.sqrt((x2-x1)**2 + (y2-y1)**2)


# Calculate total route distance
def fitness(route):
    total = 0

    for i in range(len(route)-1):
        total += distance(route[i], route[i+1])

    return total


# Generate random route
def generate_route():
    cities = list(range(1, n))
    random.shuffle(cities)

    return [0] + cities + [0]


# Initialize nests
nests = [generate_route() for _ in range(num_nests)]

# Find best nest
best_route = min(nests, key=fitness)
best_distance = fitness(best_route)

# Cuckoo Search Algorithm
for iteration in range(max_iter):

    for i in range(num_nests):

        # Generate new solution
        new_route = generate_route()

        # Replace if better
        if fitness(new_route) < fitness(nests[i]):
            nests[i] = new_route

    # Abandon poor nests
    for i in range(num_nests):
        if random.random() < pa:
            nests[i] = generate_route()

    # Update best solution
    current_best = min(nests, key=fitness)

    if fitness(current_best) < best_distance:
        best_route = current_best.copy()
        best_distance = fitness(best_route)

    print("Iteration:", iteration + 1,
          "Best Distance:", round(best_distance, 2))

# Display result
print("\nOptimized Waste Collection Route:")
print(best_route)

print("Minimum Collection Distance:",
      round(best_distance, 2))
