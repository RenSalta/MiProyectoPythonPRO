import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Black Hole")

clock = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (100, 150, 255)


class Particle:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)

        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)

        self.size = random.randint(2, 4)

    def update(self, bh_x, bh_y):
        dx = bh_x - self.x
        dy = bh_y - self.y

        speed = math.sqrt(self.vx**2 + self.vy**2)

        if speed > 8: 
            self.vx = (self.vx / speed) * 8
            self.vy = (self.vy / speed) * 8

        distance = math.sqrt(dx**2 + dy**2)

        if distance < 5:
            distance = 5

        force = 2000 / (distance ** 2)

        dx /= distance
        dy /= distance

        self.vx += dx * force * 0.01
        self.vy += dy * force * 0.01

        self.x += self.vx
        self.y += self.vy

        

        if distance < 15:
            self.x = random.randint(0, WIDTH)
            self.y = random.randint(0, HEIGHT)

            self.vx = random.uniform(-1, 1)
            self.vy = random.uniform(-1, 1)

        

    def draw(self, bh_x, bh_y):
        dx = bh_x - self.x
        dy = bh_y - self.y
        distance = math.sqrt(dx**2 + dy**2)

        max_distance = 400
        t = max(0, min(1, 1 - distance / max_distance))

        r = max(0, min(255, int(255 - t * 100)))
        g = max(0, min(255, int(220 - t * 70)))
        b = max(0, min(255, int(120 + t * 135)))

        color = (r, g, b)

        pygame.draw.circle(
            screen,
            color,
            (int(self.x), int(self.y)),
            self.size
        )

def draw_accretion_disk(surface, cx, cy):

    glow_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    pygame.draw.circle(
        glow_surface,
        (255, 100, 0, 40),
        (cx, cy),
        60,
        8
    )   

    surface.blit(glow_surface, (0, 0))

    for i in range(20, 0, -1):
        radius = 25 + i * 3 
        t = i / 20 

        r = int(255 * (1 - 0.2 * t))
        g = int(120 + 100 * (1 - t))
        b = int(50 + 205 * t)

        color = (
            max(0, min(255, r)),
            max(0, min(255, g)),
            max(0, min(255, b))
        )

        thickness = 2
        pygame.draw.circle(
            surface,
            color, 
            (cx, cy),
            radius,
            thickness
        )

    # event horizon
    pygame.draw.circle(surface, BLACK, (cx, cy), 25)

particles = [Particle() for _ in range(400)]



running = True

while running:
    clock.tick(60)

    screen.fill(BLACK)

    bh_x, bh_y = pygame.mouse.get_pos()

    draw_accretion_disk(screen, bh_x, bh_y)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for particle in particles:
        particle.update(bh_x, bh_y)
        particle.draw(bh_x, bh_y)

    pygame.display.flip()

pygame.quit()