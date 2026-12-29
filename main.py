import numpy as np
import pygame

from environment.terrain import Terrain
from physics.collision import collide_with_ground
from physics.rigid_body import RigidBody
from rendering.renderer import Renderer
from ui.controls import handle_events, is_pressed

DT = 1 / 120     # korak fizike u sekundama


def new_body():
    body = RigidBody(3, 6)
    #body.radius = 1.0
    body.angle = 0.5          # malo nagnut, da padne na ugao
    body.velocity[0] = 4.0    # baci ga udesno
    return body


pygame.init()
renderer = Renderer()
clock = pygame.time.Clock()
body = new_body()
terrain = Terrain([
    (-5, 1),
    (2, 1),
    (4, 2),
    (6, 2.5),
    (8, 1.5),
    (10, 1),
    (13, 2),
    (16, 2.5),
    (20, 1)
])
accumulator = 0.0

while handle_events():
    if is_pressed(pygame.K_r):
        body = new_body()
    accumulator += min(clock.tick(60) / 1000, 0.25)

    while accumulator >= DT:
        if pygame.mouse.get_pressed()[0]:     # sila 8 N na desnoj strani
            body.apply_force(np.array([0.0, 8.0]), body.position + np.array([3.0, 3.0]))
        body.step(DT)
        collide_with_ground(body, terrain)
        accumulator -= DT
    renderer.draw([body], terrain)

pygame.quit()