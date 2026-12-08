print("Pavan G - 1BM24CS200")

# Forest Fire Spread Simulation

forest = [
    [1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1]
]

# 0 = Empty, 1 = Tree, 2 = Burning, 3 = Burnt

forest[2][2] = 2

rows = 5
cols = 5

while True:

    new_forest = [row[:] for row in forest]
    fire_found = False

    for i in range(rows):
        for j in range(cols):

            if forest[i][j] == 2:

                fire_found = True
                new_forest[i][j] = 3

                # Check neighboring cells
                for x, y in [(0,1), (0,-1),
                             (1,0), (-1,0)]:

                    r = i + x
                    c = j + y

                    if 0 <= r < rows and 0 <= c < cols:

                        if forest[r][c] == 1:
                            new_forest[r][c] = 2

    forest = new_forest

    if not fire_found:
        break

# Display final forest
print("Final Forest:")

for row in forest:
    print(row)
