import numpy as np

GRAVITY = np.array([0.0, -9.81])

def apply_gravity(bodies):
    for body in bodies:
        body.apply_force(body.mass * GRAVITY, body.position)

def apply_all_forces(bodies, push=False, joints=()):
    apply_gravity(bodies)

    body = bodies[0]
        # guranje desne strane nagore
    if push:
        point = body.position + np.array([body.size / 2, 0.0])
        body.apply_force(np.array([0.0, 3.0]), point)

    for joint in joints:
        joint.apply()