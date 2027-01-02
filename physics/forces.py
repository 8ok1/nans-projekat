import numpy as np

GRAVITY = np.array([0.0, -9.81])

def apply_gravity(bodies):
    for body in bodies:
        body.apply_force(body.mass * GRAVITY, body.position)

def apply_all_forces(vehicle):
    bodies = vehicle.bodies()

    apply_gravity(bodies)

    for joint in vehicle.joints:
        joint.apply()

    for motor in vehicle.motors:
        motor.apply()