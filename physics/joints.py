import numpy as np

class SpringJoint:
    def __init__(self, a, b, local_a=(0, 0), local_b=(0, 0), rest_length=2.0, k=30.0, damping=1.0):
        self.a, self.b = a, b
        self.local_a = np.array(local_a, dtype=float)
        self.local_b = np.array(local_b, dtype=float)
        self.rest_length = rest_length
        self.k = k
        self.damping = damping

    def world_point(self, body, local):
        c, s = np.cos(body.angle), np.sin(body.angle)
        return body.position + np.array([[c, -s], [s, c]]) @ local

    def apply(self):
        pa = self.world_point(self.a, self.local_a)
        pb = self.world_point(self.b, self.local_b)
        d = pb - pa
        length = np.linalg.norm(d)
        if length < 1e-9:
            return
        n = d / length

        #relativna brzina tačaka
        va = self.a.point_velocity(pa - self.a.position)
        vb = self.b.point_velocity(pb - self.b.position)

        #Hukov zakon i prigušenje
        f = -self.k * (length - self.rest_length) - self.damping * np.dot(vb - va, n)
        self.b.apply_force(f * n, pb)
        self.a.apply_force(-f * n, pa)