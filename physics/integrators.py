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

def explicit_euler(bodies, dt, compute_forces, solve_contacts):
    _compute(bodies, compute_forces)
    for b in bodies:
        #položaj pa brzina
        b.position += b.velocity * dt
        b.angle += b.omega * dt
        b.velocity += b.force / b.mass * dt
        b.omega += b.torque / b.inertia * dt
    solve_contacts(bodies)


def rk4(bodies, dt, compute_forces, solve_contacts):
    start = [(b.position.copy(), b.velocity.copy(), b.angle, b.omega)
             for b in bodies]

    def derivative():
        _compute(bodies, compute_forces)
        return [(b.velocity.copy(), b.force / b.mass,
                 b.omega, b.torque / b.inertia) for b in bodies]

    def set_state(k, h):
        # stanje = početno + h * k
        for b, s, d in zip(bodies, start, k):
            b.position, b.velocity, b.angle, b.omega = (
                value + h * change for value, change in zip(s, d))

    k1 = derivative()
    set_state(k1, dt / 2)
    k2 = derivative()
    set_state(k2, dt / 2)
    k3 = derivative()
    set_state(k3, dt)
    k4 = derivative()

    average = [
        tuple((a + 2 * b + 2 * c + d) / 6 for a, b, c, d in zip(*stages))
        for stages in zip(k1, k2, k3, k4)
    ]
    set_state(average, dt)
    solve_contacts(bodies)