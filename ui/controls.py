import pygame

def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
    return True

def is_pressed(key):
    return pygame.key.get_pressed()[key]