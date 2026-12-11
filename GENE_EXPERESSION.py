
import random

# Gene expression: Binary to decimal
def expression(genes):
    return int("".join(map(str, genes)), 2)

def fitness(genes):
    x = expression(genes)
    return x * x

# Initialize population
population = [
    [random.randint(0, 1) for j in range(5)]
    for i in range(6)
]

for gen in range(20):

    # Evaluate and select
    population.sort(key=fitness, reverse=True)

    new_population = population[:2]

    while len(new_population) < 6:

        p1 = random.choice(population[:3])
        p2 = random.choice(population[:3])

        # Crossover
        point = random.randint(1, 4)
        child = p1[:point] + p2[point:]

        # Mutation
        for i in range(5):
            if random.random() < 0.1:
                child[i] = 1 - child[i]

        new_population.append(child)

    population = new_population

best = max(population, key=fitness)

print("Best genes:", best)
print("Expressed solution:", expression(best))
print("Maximum fitness:", fitness(best))
