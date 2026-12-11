
import random

# Distance matrix
dist = [
    [0, 2, 5, 7],
    [2, 0, 3, 6],
    [5, 3, 0, 4],
    [7, 6, 4, 0]
]

n = len(dist)
ants = 4
iterations = 20

alpha = 1
beta = 2
rho = 0.5

# Initialize pheromone
pheromone = [[1.0] * n for i in range(n)]

best_route = None
best_distance = float('inf')

for it in range(iterations):

    for ant in range(ants):

        route = [0]
        unvisited = list(range(1, n))

        # Construct route
        while unvisited:

            current = route[-1]

            weights = [
                pheromone[current][j] ** alpha *
                (1 / dist[current][j]) ** beta
                for j in unvisited
            ]

            next_city = random.choices(
                unvisited, weights=weights
            )[0]

            route.append(next_city)
            unvisited.remove(next_city)

        route.append(0)

        # Calculate distance
        length = sum(
            dist[route[i]][route[i+1]]
            for i in range(n)
        )

        if length < best_distance:
            best_distance = length
            best_route = route.copy()

        # Update pheromone
        for i in range(n):
            a = route[i]
            b = route[i+1]

            pheromone[a][b] += 1 / length
            pheromone[b][a] += 1 / length

    # Evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

print("Best route:", best_route)
print("Shortest distance:", best_distance)
