import random

LEFT = -1
STAY = 0
RIGHT = 1


class Particle:
    def __init__(self, position=0):
        self.position = position
        self.history = []

    def move(self, direction):
        self.position += direction
        self.history.append(direction)


def step(particles):
    num_particles = len(particles)
    possible_moves = [LEFT, STAY, RIGHT]
    moves = []

    for i in range(num_particles):
        direction = random.choice(possible_moves)
        moves.append(direction)

    for i in range(num_particles):
        particle = particles[i]
        direction = moves[i]
        particle.move(direction)


def main():
    num_particles = 3
    num_steps = 10
    starting_position = 0

    particles = []

    for i in range(num_particles):
        particle = Particle(starting_position)
        particles.append(particle)

    for i in range(num_steps):
        step(particles)

    for i in range(num_particles):
        particle_number = i + 1
        position = particles[i].position
        history = particles[i].history

        print(f"Particle {particle_number}: position={position}, moves={history}")


if __name__ == "__main__":
    main()
