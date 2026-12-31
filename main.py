import numpy as np
import pygame

from environment.terrain import Terrain
from physics.collision import solve_collisions
from physics.forces import apply_all_forces
from physics.integrators import symplectic_euler
from physics.joints import SpringJoint
from physics.rigid_body import RigidBody
from rendering.renderer import Renderer
from ui.controls import handle_events
from vehicle.vehicle import Vehicle


DT = 1 / 120



def add_spring(joints, a, b, local_a, local_b, k, damping):
    joint = SpringJoint(
        a, b,
        local_a=local_a,
        local_b=local_b,
        rest_length=1.0,
        k=k,
        damping=damping
    )

    # dužina mirovanja = početno rastojanje
    pa = joint.world_point(a, joint.local_a)
    pb = joint.world_point(b, joint.local_b)
    joint.rest_length = np.linalg.norm(pb - pa)

    joints.append(joint)


BODY_MASS = 0.5
BODY_SIZE = 0.8

WHEEL_MASS = 1.0
WHEEL_RADIUS = 0.5

# veza između blokova
BODY_K = 400.0
BODY_DAMPING = 6.0

# vešanje
WHEEL_K = 150.0
WHEEL_DAMPING = 8.0


def new_vehicle():
    left_body = RigidBody(5.0, 2.5, mass=BODY_MASS, size=BODY_SIZE)
    right_body = RigidBody(5.9, 2.5, mass=BODY_MASS, size=BODY_SIZE)

    # točkovi izvučeni ka spolja zbog stabilnosti
    left_wheel = RigidBody(4.7, 1.5, mass=WHEEL_MASS, radius=WHEEL_RADIUS)
    right_wheel = RigidBody(6.2, 1.5, mass=WHEEL_MASS, radius=WHEEL_RADIUS)

    joints = []
    h = BODY_SIZE / 2

    # veza blokova: gore, dole i dve dijagonale
    for ya, yb in [(0.3, 0.3), (-0.3, -0.3), (0.3, -0.3), (-0.3, 0.3)]:
        add_spring(joints, left_body, right_body,
                   (h, ya), (-h, yb), BODY_K, BODY_DAMPING)

    # svaki točak: dve opruge u centar točka
    for body, wheel in [(left_body, left_wheel), (right_body, right_wheel)]:
        for x in (-h, h):
            add_spring(joints, body, wheel,
                       (x, -h), (0.0, 0.0), WHEEL_K, WHEEL_DAMPING)

    return Vehicle(
        modules=[left_body, right_body],
        wheels=[left_wheel, right_wheel],
        joints=joints
    )

def main():
    pygame.init()

    renderer = Renderer()
    clock = pygame.time.Clock()
    vehicle = new_vehicle()

    terrain = Terrain([
        (-5, 4),  # zid na levoj strani
        (-3, 1),
        (8, 1),  # ravno na startu
        (9, 1.25),  # mala izbočina
        (10, 1),
        (11, 0.7),  # rupa
        (12, 1),
        (13.5, 1.6),  # brdo
        (15, 1.1),
        (16, 1.35),  # neravnine
        (16.8, 1.0),
        (17.6, 1.3),
        (18.5, 1.0),
        (22, 2.0),  # uspon
        (24, 2.0),
        (27, 1.0),  # nizbrdica
        (32, 1.0),
        (34, 4),  # zid na desnoj strani
    ])

    accumulator = 0.0

    while handle_events():
        if pygame.key.get_pressed()[pygame.K_r]:
            vehicle = new_vehicle()

        accumulator += min(clock.tick(60) / 1000, 0.25)
        bodies = vehicle.wheels + vehicle.modules

        while accumulator >= DT:
            symplectic_euler(
                bodies,
                DT,
                lambda bodies: apply_all_forces(
                    bodies,
                    push=False,
                    joints=vehicle.joints,
                    motor=True
                ),
                lambda bodies: solve_collisions(bodies, terrain)
            )
            accumulator -= DT

        renderer.draw(bodies, terrain)

    pygame.quit()


if __name__ == "__main__":
    main()