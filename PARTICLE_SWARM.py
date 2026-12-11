
import random

def fitness(x):
    return x * x

n = 10

# Initialize particles and velocities
particles = [random.uniform(-10, 10) for i in range(n)]
velocity = [0.0] * n

pbest = particles.copy()
gbest = max(particles, key=fitness)

w = 0.5
c1 = 1
c2 = 2

for iteration in range(50):

    for i in range(n):

        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocity[i] = (w * velocity[i]
            + c1 * r1 * (pbest[i] - particles[i])
            + c2 * r2 * (gbest - particles[i]))

        # Update position
        particles[i] += velocity[i]

        particles[i] = max(-10, min(10, particles[i]))

        # Update personal best
        if fitness(particles[i]) > fitness(pbest[i]):
            pbest[i] = particles[i]

    # Update global best
    gbest = max(pbest, key=fitness)

print("Best position:", gbest)
print("Maximum fitness:", fitness(gbest))
