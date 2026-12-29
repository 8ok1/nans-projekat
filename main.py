import numpy as np
import pygame

from environment.terrain import Terrain
from physics.collision import solve_collisions
from physics.forces import apply_all_forces
from physics.integrators import symplectic_euler
from physics.joints import SpringJoint
from physics.rigid_body import RigidBody
from rendering.renderer import Renderer
from ui.controls import handle_events, is_pressed
from vehicle.vehicle import Vehicle

DT = 1 / 120       # korak fizike u sekundama
DAMPING = 0.7      # probaj i 1.0
K = 10.0           # krutost opruge


def new_vehicle():
    anchor = RigidBody(7, 5)     # nepomična tačka, ne ide u integrator
    body = RigidBody(6, 5)
    wheen = RigidBody(6, 4, radius=0.5)
    spring = SpringJoint(anchor, body, rest_length=1.0, k=K, damping=DAMPING)
    spring2 = SpringJoint(anchor, wheen, rest_length=1.0, k=K, damping=DAMPING)
    vehicle = Vehicle([anchor, body], [wheen], [spring, spring2])
    return vehicle


pygame.init()
renderer = Renderer()
clock = pygame.time.Clock()
vehicle = new_vehicle()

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
        vehicle = new_vehicle()
    accumulator += min(clock.tick(60) / 1000, 0.25)

    while accumulator >= DT:
        push = pygame.mouse.get_pressed()[0]
        symplectic_euler(vehicle.wheels+vehicle.modules, DT,
                         lambda bodies: apply_all_forces(bodies, push, vehicle.joints),
                         lambda bodies: solve_collisions(bodies, terrain))
        accumulator -= DT
    renderer.draw(vehicle.wheels+vehicle.modules, terrain)

pygame.quit()