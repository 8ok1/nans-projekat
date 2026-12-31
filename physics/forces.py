import numpy as np

GRAVITY = np.array([0.0, -9.81])


def apply_gravity(bodies):
    for body in bodies:
        body.apply_force(body.mass * GRAVITY, body.position)


def apply_all_forces(bodies, push=False, joints=(), motor=False):
    apply_gravity(bodies)

    if motor:
        for body in bodies:
            if body.radius is not None:
                body.apply_torque(-0.8)

    for joint in joints:
        joint.apply()