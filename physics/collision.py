import numpy as np

def point_velocity(body, r):
    return body.velocity + body.omega * np.array([-r[1], r[0]])

def effective_mass(body, r, direction):
    # koliko se opire telo
    x = r[0] * direction[1] - r[1] * direction[0] # r X Direction
    return 1 / (1 / body.mass + x**2 / body.inertia)

def get_contacts_circle(body, terrain):
    contacts = []

    for a, b in terrain.segments:
        segment = b - a
        length_squared = np.dot(segment, segment)
        if length_squared == 0:
            continue

        #projekcija centra kruga na segment
        t = np.dot(body.position - a, segment) / length_squared
        t = np.clip(t, 0.0, 1.0)

        #najbliza tacka na segmentu
        q = a + t * segment
        difference = body.position - q
        distance = np.linalg.norm(difference)
        if distance >= body.radius:
            continue

        #normala od segmenta ka centru kruga
        if distance > 1e-9:
            normal = difference / distance
        else:
            tangent = segment / np.sqrt(length_squared)
            normal = np.array([-tangent[1], tangent[0]])
        if normal[1] < 0:
            normal = -normal

        contacts.append({"point": q, "normal": normal, "depth": body.radius - distance})
    return contacts

def get_contacts_square(body, terrain):
    contacts = []

    for p in body.corners():
        for a, b in terrain.segments:
            segment = b - a
            length_squared = np.dot(segment, segment)
            if length_squared == 0:
                continue

            projection = np.dot(p - a, segment) / length_squared
            if not 0.0 <= projection <= 1.0:
                continue

            q = a + projection * segment

            # normalizovana normala segmenta
            tangent = segment / np.sqrt(length_squared)
            normal = np.array([-tangent[1], tangent[0]])

            # normalu usmeravamo nagore
            if normal[1] < 0:
                normal = -normal

            #pozitivno iznad, negativno ispod
            distance = np.dot(p - q, normal)
            if distance < 0:
                contacts.append({
                    "point": q,
                    "normal": normal,
                    "depth": -distance
                })
    return contacts

def solve_velocity(body, contacts, restitution=0.2, friction=1, iterations=10):
    normal_total = [0.0] * len(contacts)
    friction_total = [0.0] * len(contacts)
    targets = []

    # pocetna ciljna v za svaki kontakt
    for contact in contacts:
        point = contact["point"]
        normal = contact["normal"]

        r = point - body.position
        vn = np.dot(point_velocity(body, r), normal)

        target = -restitution * vn if vn < -0.5 else 0.0
        targets.append(target)

    for _ in range(iterations):  # kontakti uticu medjusobno
        for i, contact in enumerate(contacts):
            point = contact["point"]
            normal = contact["normal"]
            tangent = np.array([-normal[1], normal[0]])
            r = point - body.position

            # 1 normalni impuls
            vn = np.dot(point_velocity(body, r), normal)
            j = (targets[i] - vn) * effective_mass(body, r, normal)
            new_total = max(normal_total[i] + j, 0.0)
            body.apply_impulse((new_total - normal_total[i]) * normal, point)
            normal_total[i] = new_total

            # 2 frikcioni
            vt = np.dot(point_velocity(body, r), tangent)
            j = -vt * effective_mass(body, r, tangent)
            limit = friction * normal_total[i]
            new_total = np.clip(friction_total[i] + j, -limit, limit)
            body.apply_impulse((new_total - friction_total[i]) * tangent, point)
            friction_total[i] = new_total

def solve_position(body, contacts):
    deepest = max(contacts, key=lambda c: c["depth"])
    slop = 0.01
    correction_percentage = 0.8
    correction = max(deepest["depth"] - slop, 0.0)
    body.position += (deepest["normal"] * correction * correction_percentage)

def collide_with_ground(body, terrain, restitution=0.2, friction = 0.5, iterations = 10):
    if body.is_square():
        contacts = get_contacts_square(body, terrain)
    else:
        contacts = get_contacts_circle(body, terrain)
    if not contacts:
        return

    solve_velocity(body, contacts, restitution, friction, iterations)
    solve_position(body, contacts)