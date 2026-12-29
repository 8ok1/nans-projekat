import numpy as np

def _compute(bodies, compute_forces):
    for b in bodies:
        b.force, b.torque = np.zeros(2), 0.0
    compute_forces(bodies)

def symplectic_euler(bodies, dt, compute_forces, solve_contacts):
    _compute(bodies, compute_forces)
    # brzina
    for b in bodies:
        b.velocity += b.force / b.mass * dt
        b.omega += b.torque / b.inertia * dt
    # sudar
    solve_contacts(bodies)
    # položaj
    for b in bodies:
        b.position += b.velocity * dt
        b.angle += b.omega * dt