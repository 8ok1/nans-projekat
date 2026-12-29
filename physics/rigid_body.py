import numpy as np

GRAVITY = np.array([0.0, -9.81])

class RigidBody:
    def __init__(self, x, y, mass = 1.0, size = 1.0, radius = None):
        self.position = np.array([x, y], dtype=float)
        self.velocity = np.array([0.0, 0.0])

        self.angle = 0.0
        self.omega = 0.0

        self.mass = mass
        self.size = size
        self.radius = radius

        if radius is not None:
            self.inertia = 0.5 * mass * radius ** 2
        else:
            self.inertia = mass * size ** 2 / 6

        self.force = np.zeros(2) #zbir sila u koraku
        self.torque = 0.0   #zbir momenata

    def is_square(self):
        return True if self.radius is None else False

    def apply_force(self, force, point):
        r = point - self.position
        self.force += force
        self.torque += r[0] * force[1] - r[1] * force[0]

    def apply_torque(self, torque):
        self.torque += torque

    def apply_impulse(self, impulse, point):
        r = point - self.position
        self.velocity += np.array(impulse) / self.mass
        self.omega += (r[0] * impulse[1] - r[1] * impulse[0]) / self.inertia

    def step(self, dt):
        self.velocity += (self.force / self.mass + GRAVITY) * dt
        self.omega += self.torque / self.inertia * dt
        self.position += self.velocity * dt
        self.angle += self.omega * dt
        self.force = np.zeros(2)
        self.torque = 0.0

    def corners(self):
        side = self.size / 2
        corners = np.array([[-side, -side], [side, -side], [side, side], [-side, side]])
        cos, sin = np.cos(self.angle), np.sin(self.angle)
        R = np.array([[cos, -sin], [sin, cos]]) #matrica rotacije
        return corners @ R.T + self.position
