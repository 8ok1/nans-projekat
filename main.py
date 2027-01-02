
import pygame

from environment.terrain import Terrain
from physics.collision import solve_collisions
from physics.forces import apply_all_forces
from physics.integrators import symplectic_euler
from physics.joints import SpringJoint
from parameters.params import Params
from ui.simulation_controls import SimulationControls
from vehicle.motor import Motor
from physics.rigid_body import RigidBody
from ui.renderer import Renderer
from ui.controls import handle_events, get_motor_direction
from vehicle.vehicle import Vehicle


DT = 1 / 240

BODY_MASS = 0.8
BODY_SIZE = 1.0

WHEEL_MASS = 1.0
WHEEL_RADIUS = 0.4

BODY_K = 600.0
BODY_DAMPING = 15.0

WHEEL_K = 200.0
WHEEL_DAMPING = 12.0

MOTOR_TORQUE = 2.0

def new_vehicle(p):
    left_body = RigidBody(5.0, 2.6, mass=BODY_MASS, size=BODY_SIZE)
    right_body = RigidBody(6.1, 2.6, mass=BODY_MASS, size=BODY_SIZE)

    left_wheel = RigidBody(5.0, 1.5, mass=WHEEL_MASS, radius=WHEEL_RADIUS)
    right_wheel = RigidBody(6.1, 1.5, mass=WHEEL_MASS, radius=WHEEL_RADIUS)

    joints = [
        # blok - blok: gore i dole
        SpringJoint(left_body, right_body,
                    local_a=(0.5, 0.35), local_b=(-0.5, 0.35),
                    rest_length=0.1, k=BODY_K, damping=BODY_DAMPING),
        SpringJoint(left_body, right_body,
                    local_a=(0.5, -0.35), local_b=(-0.5, -0.35),
                    rest_length=0.1, k=BODY_K, damping=BODY_DAMPING),

        # blok blok: dijagonale
        SpringJoint(left_body, right_body,
                    local_a=(0.5, 0.35), local_b=(-0.5, -0.35),
                    rest_length=0.707, k=BODY_K, damping=BODY_DAMPING),
        SpringJoint(left_body, right_body,
                    local_a=(0.5, -0.35), local_b=(-0.5, 0.35),
                    rest_length=0.707, k=BODY_K, damping=BODY_DAMPING),

        # levi točak
        SpringJoint(left_body, left_wheel,
                    local_a=(-0.5, -0.5), local_b=(0.0, 0.0),
                    rest_length=0.781, k=WHEEL_K, damping=WHEEL_DAMPING),
        SpringJoint(left_body, left_wheel,
                    local_a=(0.5, -0.5), local_b=(0.0, 0.0),
                    rest_length=0.781, k=WHEEL_K, damping=WHEEL_DAMPING),

        # desni točak
        SpringJoint(right_body, right_wheel,
                    local_a=(-0.5, -0.5), local_b=(0.0, 0.0),
                    rest_length=0.781, k=WHEEL_K, damping=WHEEL_DAMPING),
        SpringJoint(right_body, right_wheel,
                    local_a=(0.5, -0.5), local_b=(0.0, 0.0),
                    rest_length=0.781, k=WHEEL_K, damping=WHEEL_DAMPING),
    ]

    motors = [
        Motor(left_wheel, left_body, torque=MOTOR_TORQUE),
        Motor(right_wheel, right_body, torque=MOTOR_TORQUE),
    ]

    return Vehicle(
        modules=[left_body, right_body],
        wheels=[left_wheel, right_wheel],
        joints=joints,
        motors=motors,
    )

pygame.init()

renderer = Renderer()
clock = pygame.time.Clock()
params = Params()
sim = SimulationControls(params)
vehicle = new_vehicle(params)
terrain = Terrain([(-5, 1), (20, 1)])
accumulator = 0.0

while handle_events(sim):
    if sim.reset_requested:
        vehicle = new_vehicle(params)
        accumulator = 0.0
        sim.reset_requested = False

    sim.apply(vehicle)
    for motor in vehicle.motors:
        motor.direction = get_motor_direction()

    frame_time = min(clock.tick(60) / 1000, 0.25)

    if not sim.paused:
        accumulator += frame_time
        while accumulator >= params.dt:
            symplectic_euler(
                vehicle.bodies(),
                params.dt,
                lambda bodies: apply_all_forces(vehicle),
                lambda bodies: solve_collisions(bodies, terrain, params.friction)
            )
            accumulator -= params.dt

    renderer.draw(vehicle.bodies(), terrain, sim)

pygame.quit()