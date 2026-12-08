print("Pavan G - 1BM24CS200")

import random

grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

ants = 20
iterations = 50
alpha = 1
beta = 2
evaporation = 0.5

pheromone = {
    (r, c): 1.0
    for r in range(5) for c in range(5)
    if grid[r][c] == 0
}

def neighbors(pos, visited):
    r, c = pos
    moves = [(r-1,c), (r+1,c), (r,c-1), (r,c+1)]
    return [
        (x, y) for x, y in moves
        if 0 <= x < 5 and 0 <= y < 5
        and grid[x][y] == 0
        and (x, y) not in visited
    ]

best_path = None

for _ in range(iterations):
    paths = []

    for _ in range(ants):
        path = [start]
        current = start

        while current != goal:
            choices = neighbors(current, path)
            if not choices:
                break

            weights = [
                pheromone[p] ** alpha *
                (1 / (abs(p[0]-goal[0]) +
                      abs(p[1]-goal[1]) + 1)) ** beta
                for p in choices
            ]

            current = random.choices(
                choices, weights=weights, k=1
            )[0]
            path.append(current)

        if current == goal:
            paths.append(path)

    for p in pheromone:
        pheromone[p] *= (1 - evaporation)

    for path in paths:
        deposit = 1 / len(path)
        for cell in path:
            pheromone[cell] += deposit

    if paths:
        shortest = min(paths, key=len)
        if best_path is None or len(shortest) < len(best_path):
            best_path = shortest

if best_path:
    print("Best path:", best_path)
    print("Path length:", len(best_path) - 1)

    for r in range(5):
        for c in range(5):
            pos = (r, c)
            if pos == start:
                print("S", end=" ")
            elif pos == goal:
                print("G", end=" ")
            elif pos in best_path:
                print("*", end=" ")
            elif grid[r][c] == 1:
                print("#", end=" ")
            else:
                print(".", end=" ")
        print()
else:
    print("No path found")
