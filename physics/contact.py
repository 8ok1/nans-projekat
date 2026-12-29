import numpy as np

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

        # normala segmenta usmerena nagore
        tangent = segment / np.sqrt(length_squared)
        up = np.array([-tangent[1], tangent[0]])
        if up[1] < 0:
            up = -up

        if 0 < t < 1 and np.dot(difference, up) < 0:   # centar je ispod terena
            normal, depth = up, body.radius + distance
        elif distance > 1e-9:
            normal, depth = difference / distance, body.radius - distance
        else:
            normal, depth = up, body.radius
        contacts.append({"point": q, "normal": normal, "depth": depth})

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

            # normalizovana normala segmenta, usmerena nagore
            tangent = segment / np.sqrt(length_squared)
            normal = np.array([-tangent[1], tangent[0]])
            if normal[1] < 0:
                normal = -normal

            #pozitivno iznad, negativno ispod
            distance = np.dot(p - q, normal)
            if distance < 0:
                contacts.append({"point": q, "normal": normal, "depth": -distance})
    return contacts

def get_contacts_vertices(body, terrain):
    c, s = np.cos(body.angle), np.sin(body.angle)
    R = np.array([[c, -s], [s, c]])
    half = body.size / 2
    contacts = []

    for v in {tuple(p) for segment in terrain.segments for p in segment}:
        local = R.T @ (v - body.position)#vrh u koordinatama tela
        overlap = half - np.abs(local)
        if np.any(overlap <= 0):
            continue
        axis = np.argmin(overlap) #najbliza stranica
        n = np.zeros(2)
        n[axis] = -np.sign(local[axis])
        contacts.append({"point": np.array(v), "normal": R @ n, "depth": overlap[axis]})
    return contacts

#get_contacts_circle_circle() - novo
#get_contacts_square_square() – novo, SAT.
#get_contacts_circle_square() – novo.