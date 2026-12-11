
import random

def fitness(x):
    return x * x

n = 10
iterations = 50
pa = 0.25

# Initialize nests
nests = [random.uniform(-10, 10) for i in range(n)]

best = max(nests, key=fitness)

for it in range(iterations):

    for i in range(n):

        # Generate new solution using Levy-like step
        u = random.gauss(0, 1)
        v = random.gauss(0, 1)

        step = u / (abs(v) ** (1/3) + 0.01)

        new = nests[i] + 0.1 * step
        new = max(-10, min(10, new))

        j = random.randint(0, n-1)

        if fitness(new) > fitness(nests[j]):
            nests[j] = new

    # Abandon worst nests
    for i in range(n):
        if random.random() < pa:
            nests[i] = random.uniform(-10, 10)

    current = max(nests, key=fitness)

    if fitness(current) > fitness(best):
        best = current

print("Best solution:", best)
print("Maximum fitness:", fitness(best))

