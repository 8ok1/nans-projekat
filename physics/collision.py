import numpy as np
from itertools import combinations

from physics.contact import(
    get_contacts_circle_ground,
    get_contacts_square_ground,
    get_contacts_vertices_ground,
    get_contacts_circle_circle,
    get_contacts_circle_square,
    get_contacts_square_square)


def collision_with_ground(body, terrain, restitution=0.2, friction=0.5, iterations=10):
    if body.is_square():
        contacts = get_contacts_square_ground(body, terrain) + get_contacts_vertices_ground(body, terrain)
    else:
        contacts = get_contacts_circle_ground(body, terrain)

    if not contacts:
        return

    solve_velocity_ground(body, contacts, restitution, friction, iterations)
    deepest = max(contacts, key=lambda c: c["depth"])
    body.position += deepest["normal"] * max(deepest["depth"] - 0.01, 0.0) * 0.8

def solve_velocity_ground(body, contacts, restitution=0.2, friction=0.5, iterations=10):
    normal_total = [0.0] * len(contacts)
    friction_total = [0.0] * len(contacts)
    targets = []

    for c in contacts:
        r = c["point"] - body.position
        vn = np.dot(body.point_velocity(r), c["normal"])
        targets.append(-restitution * vn if vn < -0.5 else 0.0)

    for _ in range(iterations):
        for i, c in enumerate(contacts):
            point, normal = c["point"], c["normal"]
            tangent = np.array([-normal[1], normal[0]])
            r = point - body.position

            #normalni impuls
            vn = np.dot(body.point_velocity(r), normal)
            j = (targets[i] - vn) * body.effective_mass(r, normal)
            new = max(normal_total[i] + j, 0.0)
            body.apply_impulse((new - normal_total[i]) * normal, point)
            normal_total[i] = new

            #frikcioni
            vt = np.dot(body.point_velocity(r), tangent)
            j = -vt * body.effective_mass(r, tangent)
            limit = friction * normal_total[i]
            new = np.clip(friction_total[i] + j, -limit, limit)
            body.apply_impulse((new - friction_total[i]) * tangent, point)
            friction_total[i] = new

def collision_between_bodies(a, b, friction=0.5):
    if a.radius is not None and b.radius is not None:
        contacts = get_contacts_circle_circle(a, b)
    elif a.radius is not None:
        contacts = get_contacts_circle_square(a, b)
    elif b.radius is not None:
        contacts = get_contacts_circle_square(b, a)

        #preokretanje normale zbog redosleda tela u solveru
        for c in contacts:
            c["normal"] = -c["normal"]
    else:
        contacts = get_contacts_square_square(a, b)

    if not contacts:
        return

    solve_velocity_pair(a, b, contacts, friction=friction)

    c = max(contacts, key=lambda c: c["depth"])
    correction = max(c["depth"] - 0.01, 0.0) * 0.8

    inv_a, inv_b = 1 / a.mass, 1 / b.mass
    total = inv_a + inv_b

    a.position -= c["normal"] * correction * inv_a / total
    b.position += c["normal"] * correction * inv_b / total

def solve_velocity_pair(a, b, contacts, restitution=0.2, friction=0.5, iterations=10):
    normal_total = [0.0] * len(contacts)
    friction_total = [0.0] * len(contacts)
    targets = []

    for c in contacts:
        r_a = c["point"] - a.position
        r_b = c["point"] - b.position

        rv = b.point_velocity(r_b) - a.point_velocity(r_a)
        vn = np.dot(rv, c["normal"])
        targets.append(-restitution * vn if vn < -0.5 else 0.0)

    for _ in range(iterations):
        for i, c in enumerate(contacts):
            point, normal = c["point"], c["normal"]
            tangent = np.array([-normal[1], normal[0]])

            ra = point - a.position
            rb = point - b.position

            cross_a = ra[0] * normal[1] - ra[1] * normal[0]
            cross_b = rb[0] * normal[1] - rb[1] * normal[0]

            k = (1 / a.mass + 1 / b.mass
                 + cross_a**2 / a.inertia
                 + cross_b**2 / b.inertia)

            rv = b.point_velocity(rb) - a.point_velocity(ra)
            j = (targets[i] - np.dot(rv, normal)) / k

            new = max(normal_total[i] + j, 0.0)
            impulse = (new - normal_total[i]) * normal

            a.apply_impulse(-impulse, point)
            b.apply_impulse(impulse, point)
            normal_total[i] = new

            cross_a = ra[0] * tangent[1] - ra[1] * tangent[0]
            cross_b = rb[0] * tangent[1] - rb[1] * tangent[0]

            k = (1 / a.mass + 1 / b.mass
                 + cross_a**2 / a.inertia
                 + cross_b**2 / b.inertia)

            rv = b.point_velocity(rb) - a.point_velocity(ra)
            jt = -np.dot(rv, tangent) / k

            limit = friction * normal_total[i]
            new = np.clip(friction_total[i] + jt, -limit, limit)
            impulse = (new - friction_total[i]) * tangent

            a.apply_impulse(-impulse, point)
            b.apply_impulse(impulse, point)
            friction_total[i] = new

def solve_collisions(bodies, terrain, friction=0.5):
    for body in bodies:
        collision_with_ground(body, terrain, friction=friction)

    for a, b in combinations(bodies, 2):
        collision_between_bodies(a, b, friction)
