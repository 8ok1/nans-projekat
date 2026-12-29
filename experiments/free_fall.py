import pygame

from environment.terrain import Terrain
from physics.collision import collide_with_ground
from physics.rigid_body import RigidBody
from rendering.renderer import Renderer
from ui.controls import handle_events, is_pressed

DT = 1 / 120     # korak fizike u sekundama


def new_square():
    body = RigidBody(6, 10)
    body.angle = 0.5          # malo nagnut, da padne na ugao
    return body

def new_circle():
    body = RigidBody(12, 10)
    body.radius = 0.5
    body.velocity[0] = 2
    return body

def free_fall():
    pygame.init()
    renderer = Renderer()
    clock = pygame.time.Clock()
    circle = new_circle()
    square = new_square()

    terrain = Terrain([
        (-5, 1),
        (20, 1)
    ])
    accumulator = 0.0

    while handle_events():
        accumulator += min(clock.tick(60) / 1000, 0.25)

        while accumulator >= DT:
            circle.step(DT)
            square.step(DT)
            collide_with_ground(circle, terrain)
            collide_with_ground(square, terrain)
            accumulator -= DT
        renderer.draw([circle, square], terrain)

    pygame.quit()

free_fall()