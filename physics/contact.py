import numpy as np

def get_contacts_circle_ground(body, terrain):
    contacts = []

    for a, b in terrain.segments:
        segment = b - a
        length_sq = np.dot(segment, segment)

        if length_sq == 0:
            continue

        t = np.clip(np.dot(body.position - a, segment) / length_sq, 0, 1)
        point = a + t * segment

        difference = body.position - point
        distance = np.linalg.norm(difference)

        if distance >= body.radius:
            continue

        tangent = segment / np.sqrt(length_sq)
        normal = np.array([-tangent[1], tangent[0]])

        if normal[1] < 0:
            normal = -normal

        if 0 < t < 1 and np.dot(difference, normal) < 0:
            depth = body.radius + distance
        elif distance > 1e-9:
            normal = difference / distance
            depth = body.radius - distance
        else:
            depth = body.radius

        contacts.append({
            "point": point,
            "normal": normal,
            "depth": depth
        })

    return contacts

def get_contacts_square_ground(body, terrain):
    contacts = []

    for p in body.corners():
        for a, b in terrain.segments:
            segment = b - a
            length_sq = np.dot(segment, segment)

            if length_sq == 0:
                continue

            t = np.dot(p - a, segment) / length_sq

            if not 0 <= t <= 1:
                continue

            point = a + t * segment
            tangent = segment / np.sqrt(length_sq)
            normal = np.array([-tangent[1], tangent[0]])

            if normal[1] < 0:
                normal = -normal

            distance = np.dot(p - point, normal)

            if distance < 0:
                contacts.append({
                    "point": point,
                    "normal": normal,
                    "depth": -distance
                })

    return contacts

def get_contacts_vertices_ground(body, terrain):
    c, s = np.cos(body.angle), np.sin(body.angle)
    R = np.array([[c, -s], [s, c]])
    half = body.size / 2
    contacts = []

    vertices = {tuple(p) for segment in terrain.segments for p in segment}

    for vertex in vertices:
        local = R.T @ (np.array(vertex) - body.position)
        overlap = half - np.abs(local)

        if np.any(overlap <= 0):
            continue

        axis = np.argmin(overlap)
        direction = np.zeros(2)
        direction[axis] = -np.sign(local[axis])

        contacts.append({
            "point": np.array(vertex),
            "normal": R @ direction,
            "depth": overlap[axis]
        })

    return contacts


def get_contacts_circle_circle(a, b):
    difference = b.position - a.position
    distance = np.linalg.norm(difference)
    radius_sum = a.radius + b.radius

    if distance >= radius_sum:
        return []

    normal = difference / distance if distance > 1e-9 else np.array([1.0, 0.0])

    point_a = a.position + normal * a.radius
    point_b = b.position - normal * b.radius

    return [{
        "point": (point_a + point_b) / 2,
        "normal": normal,
        "depth": radius_sum - distance
    }]

def get_contacts_circle_square(circle, square):
    c, s = np.cos(square.angle), np.sin(square.angle)
    R = np.array([[c, -s], [s, c]])

    half = square.size / 2
    local = R.T @ (circle.position - square.position)
    closest = np.clip(local, -half, half)

    difference = closest - local
    distance = np.linalg.norm(difference)

    if distance >= circle.radius:
        return []

    if distance > 1e-9:
        normal = R @ (difference / distance)
        depth = circle.radius - distance
    else:
        overlap = half - np.abs(local)
        axis = np.argmin(overlap)

        direction = np.zeros(2)
        direction[axis] = -1 if local[axis] >= 0 else 1

        normal = R @ direction
        depth = circle.radius + overlap[axis]

        closest = local.copy()
        closest[axis] = np.sign(local[axis]) * half

    return [{
        "point": square.position + R @ closest,
        "normal": normal,
        "depth": depth
    }]

def get_contacts_square_square(a, b):
    corners_a = a.corners()
    corners_b = b.corners()

    axes = []

    for corners in (corners_a, corners_b):
        for i in range(2):
            edge = corners[(i + 1) % 4] - corners[i]
            axis = np.array([-edge[1], edge[0]])
            axis /= np.linalg.norm(axis)
            axes.append(axis)

    min_overlap = float("inf")
    best_axis = None

    for axis in axes:
        projection_a = corners_a @ axis
        projection_b = corners_b @ axis

        overlap = min(projection_a.max(), projection_b.max()) - max(
            projection_a.min(), projection_b.min()
        )

        if overlap <= 0:
            return []

        if overlap < min_overlap:
            min_overlap = overlap
            best_axis = axis

    if np.dot(b.position - a.position, best_axis) < 0:
        best_axis = -best_axis

    support_a = corners_a[np.argmax(corners_a @ best_axis)]
    support_b = corners_b[np.argmin(corners_b @ best_axis)]

    return [{
        "point": (support_a + support_b) / 2,
        "normal": best_axis,
        "depth": min_overlap
    }]
