import pygame

def handle_events(sim):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            sim.on_key(event.key)
    return True

def is_pressed(key):
    return pygame.key.get_pressed()[key]

def get_motor_direction():
    keys = pygame.key.get_pressed()

    if keys[pygame.K_d] and not keys[pygame.K_a]:
        return -1

    if keys[pygame.K_a] and not keys[pygame.K_d]:
        return 1

    return 0
