print("Pavan G - 1BM24CS200")
import random

jobs = {
    "J1": {"processing": 3, "due": 5},
    "J2": {"processing": 2, "due": 7},
    "J3": {"processing": 5, "due": 10},
    "J4": {"processing": 1, "due": 4},
}

def fitness(schedule):
    time = 0
    total_tardiness = 0

    for job in schedule:
        time += jobs[job]["processing"]
        tardiness = max(0, time - jobs[job]["due"])
        total_tardiness += tardiness

    # Higher fitness means a better schedule
    return 1 / (1 + total_tardiness)

def crossover(parent1, parent2):
    # Order-preserving crossover
    n = len(parent1)
    a, b = sorted(random.sample(range(n), 2))

    child = [None] * n
    child[a:b] = parent1[a:b]

    remaining = [
        job for job in parent2 if job not in child
    ]

    k = 0
    for i in range(n):
        if child[i] is None:
            child[i] = remaining[k]
            k += 1

    return child

def mutate(schedule, rate=0.2):
    child = schedule[:]

    if random.random() < rate:
        i, j = random.sample(range(len(child)), 2)
        child[i], child[j] = child[j], child[i]

    return child

def genetic_algorithm(
    population_size=50,
    generations=200
):
    job_names = list(jobs.keys())

    population = [
        random.sample(job_names, len(job_names))
        for _ in range(population_size)
    ]

    for _ in range(generations):
        population.sort(
            key=fitness, reverse=True
        )

        # Preserve the best schedules
        new_population = population[:2]

        while len(new_population) < population_size:
            p1, p2 = random.choices(
                population[:20], k=2
            )

            child = crossover(p1, p2)
            child = mutate(child)
            new_population.append(child)

        population = new_population

    best = max(population, key=fitness)
    return best

best_schedule = genetic_algorithm()

print("Best schedule:", best_schedule)
print("Fitness:", fitness(best_schedule))