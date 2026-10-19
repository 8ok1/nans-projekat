import pygame
from perlin_noise import PerlinNoise

GRID = 100
CELL = 6
COLORS = [
    (30, 70, 160),    # water
    (230, 210, 140),  # sand
    (60, 150, 60),    # grass
    (0, 100, 0),  # hills
]
THRESHOLDS = [-0.05, 0.0, 0.12]  # boundaries between the 4 colors

def pick_color(value):
    for limit, color in zip(THRESHOLDS, COLORS):
        if value < limit:
            return color
    return COLORS[-1]

def draw_land():
    for y in range(GRID):
        for x in range(GRID):
            color = pick_color(noise([y / GRID, x / GRID]))
            pygame.draw.rect(screen, color, (x * CELL, y * CELL, CELL, CELL))
    pygame.display.flip()

if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((GRID * CELL, GRID * CELL))

    noise = PerlinNoise(octaves=4, seed=5)

    draw_land()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()