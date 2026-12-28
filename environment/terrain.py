import numpy as np

class Terrain:
    def __init__(self, points):
        self.points = [np.array(point, dtype=float) for point in points]
        self.segments = [(self.points[i], self.points[i+1]) for i in range(len(self.points)-1)]

    def height_at(self, x):
        for a, b in self.segments:
            dx = b[0] - a[0]

            if abs(dx) < 1e-9:
                continue

            if min(a[0], b[0]) <= x <= max(a[0], b[0]):
                t = (x - a[0]) / dx
                return a[1] + t * (b[1] - a[1])

        return None
