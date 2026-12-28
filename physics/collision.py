import numpy as np

def point_velocity(body, r):
    return body.velocity + body.omega * np.array([-r[1], r[0]])

def collide_with_ground(body, ground_y, restitution=0.2, iterations=10):
    points = [p for p in body.corners() if p[1]<ground_y]
    if not points:
        return

    normal = np.array([0.0, 1.0])
    depth = ground_y - min(p[1] for p in points)
    targets = []
    for p in points:
        vn = np.dot(point_velocity(body, p-body.position), normal)
        targets.append(-restitution * vn if vn < -0.5 else 0.0)

    total = [0.0] * len(points) #ukupan impuls
    for _ in range(iterations): #kontakti uticu medjusobno
        for i, p in enumerate(points):
            r = p - body.position
            vn = np.dot(point_velocity(body, r), normal)
            r_x_n = r[0] * normal[1] - r[1] * normal[0]
            j = (targets[i] - vn) / (1 / body.mass + r_x_n ** 2 / body.inertia)
            new_total = max(total[i] + j, 0.0)  # tlo samo gura
            body.apply_impulse((new_total - total[i]) * normal, p)
            total[i] = new_total

    body.position += normal * depth  # izvuci telo iz tla