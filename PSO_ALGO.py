print("Pavan G - 1BM24CS200")

import numpy as np

# Problem parameters
profit_A = 40
profit_B = 30
hours_A = 2
hours_B = 1
total_hours = 40

# PSO parameters
n_particles = 30
n_iterations = 100
w = 0.7
c1 = 1.5
c2 = 1.5

# Variable bounds: [Product A, Product B]
lower = np.array([0.0, 0.0])
upper = np.array([10.0, 20.0])

# Calculate profit
def calculate_profit(x):
    return profit_A * x[0] + profit_B * x[1]

# Repair positions to satisfy constraints
def repair(x):
    x = np.clip(x, lower, upper)

    hours_used = hours_A * x[0] + hours_B * x[1]

    if hours_used > total_hours:
        x = x * (total_hours / hours_used)

    return x

# Initialize particle positions and velocities
positions = np.random.uniform(
    lower, upper, (n_particles, 2)
)

for i in range(n_particles):
    positions[i] = repair(positions[i])

velocities = np.zeros((n_particles, 2))

# Initialize personal bests
pbest = positions.copy()
pbest_profit = np.array([
    calculate_profit(x) for x in positions
])

# Initialize global best
best_idx = np.argmax(pbest_profit)
gbest = pbest[best_idx].copy()
gbest_profit = pbest_profit[best_idx]

# PSO main loop
for iteration in range(n_iterations):

    for i in range(n_particles):

        r1 = np.random.rand(2)
        r2 = np.random.rand(2)

        # Update velocity
        velocities[i] = (
            w * velocities[i]
            + c1 * r1 * (pbest[i] - positions[i])
            + c2 * r2 * (gbest - positions[i])
        )

        # Update position and repair constraints
        positions[i] = repair(
            positions[i] + velocities[i]
        )

        # Calculate current profit
        profit = calculate_profit(positions[i])

        # Update personal best
        if profit > pbest_profit[i]:
            pbest[i] = positions[i].copy()
            pbest_profit[i] = profit

        # Update global best
        if profit > gbest_profit:
            gbest = positions[i].copy()
            gbest_profit = profit

# Display results
print("Optimal Product A quantity:", round(gbest[0], 2))
print("Optimal Product B quantity:", round(gbest[1], 2))
print("Maximum profit: Rs.", round(gbest_profit, 2))

print(
    "Hours used:",
    round(hours_A * gbest[0] + hours_B * gbest[1], 2)
)
