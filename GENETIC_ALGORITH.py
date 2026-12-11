
import random

def fitness(x):
    return x * x

# Initialize population
population = [random.randint(0, 31) for i in range(6)]

for gen in range(20):

    # Selection
    population.sort(key=fitness, reverse=True)

    new_population = population[:2]

    # Crossover
    while len(new_population) < 6:
        p1 = random.choice(population[:3])
        p2 = random.choice(population[:3])

        child = (p1 + p2) // 2

        # Mutation
        if random.random() < 0.1:
            child = random.randint(0, 31)

        new_population.append(child)

    population = new_population

best = max(population, key=fitness)

print("Best solution:", best)
print("Maximum fitness:", fitness(best))
