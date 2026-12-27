import numpy as np
import pygame

from physics.rigid_body import GRAVITY, RigidBody
from rendering.renderer import Renderer
from ui.controls import handle_events, is_pressed

DT = 1 / 120   # korak fizike u sekundama

pygame.init()
renderer = Renderer()
clock = pygame.time.Clock()
body = RigidBody(10, 6)
accumulator = 0.0

while handle_events():
    if is_pressed(pygame.K_r):                   # R = ispocetka
        body = RigidBody(10, 6)
    accumulator += min(clock.tick(60) / 1000, 0.25)

    push = pygame.mouse.get_pressed()[0] or is_pressed(pygame.K_UP)
    gravity_on = is_pressed(pygame.K_g)          # gravitacija samo dok drzis G

    while accumulator >= DT:
        if not gravity_on:
            body.apply_force(-body.mass * GRAVITY, body.position)   # ponisti gravitaciju
        if push:                                 # sila 2 N na desnoj strani
            body.apply_force(np.array([0.0, 20.0]), body.position + np.array([20, 0.0]))
        body.step(DT)
        accumulator -= DT
    renderer.draw(body)

pygame.quit()