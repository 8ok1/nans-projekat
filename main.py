import numpy as np
import pygame

from physics.collision import collide_with_ground
from physics.rigid_body import RigidBody
from rendering.renderer import Renderer
from ui.controls import handle_events, is_pressed

DT = 1 / 120     # korak fizike u sekundama
GROUND_Y = 1.0   # visina tla u metrima


def new_body():
    body = RigidBody(10, 8)
    body.angle = 0.5          # da padne na ugao
    return body

pygame.init()
renderer = Renderer()
clock = pygame.time.Clock()
body = new_body()
accumulator = 0.0

while handle_events():
    if is_pressed(pygame.K_r):
        body = new_body()
    accumulator += min(clock.tick(60) / 1000, 0.25)

    while accumulator >= DT:
        if pygame.mouse.get_pressed()[0]:     # sila 8 N na desnoj strani
            body.apply_force(np.array([0.0, 8.0]), body.position + np.array([0.5, 0.0]))
        body.step(DT)
        collide_with_ground(body, GROUND_Y)
        accumulator -= DT
    renderer.draw(body, GROUND_Y)

pygame.quit()