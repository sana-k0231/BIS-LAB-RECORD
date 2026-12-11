

import random

def fitness(x):
    return -(x - 3) ** 2

n = 10
iterations = 50

# Initialize cells
cells = [random.uniform(-10, 10) for i in range(n)]

for t in range(iterations):

    new_cells = cells.copy()

    for i in range(n):

        # Find neighbors
        left = cells[(i - 1) % n]
        right = cells[(i + 1) % n]

        neighbors = [left, cells[i], right]

        # Select best neighbor
        best = max(neighbors, key=fitness)

        # Update cell state
        new_cells[i] = best + random.uniform(-0.5, 0.5)

        new_cells[i] = max(-10, min(10, new_cells[i]))

    cells = new_cells

best = max(cells, key=fitness)

print("Best solution:", best)
print("Maximum fitness:", fitness(best))
