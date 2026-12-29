import numpy as np
from physics.contact import get_contacts_circle, get_contacts_square, get_contacts_vertices

def solve_velocity(body, contacts, restitution=0.2, friction=1.0, iterations=10):
    normal_total = [0.0] * len(contacts)
    friction_total = [0.0] * len(contacts)
    targets = []

    # pocetna ciljna v za svaki kontakt
    for contact in contacts:
        point = contact["point"]
        normal = contact["normal"]

        r = point - body.position
        vn = np.dot(body.point_velocity(r), normal)

        target = -restitution * vn if vn < -0.5 else 0.0
        targets.append(target)

    for _ in range(iterations):  # kontakti uticu medjusobno
        for i, contact in enumerate(contacts):
            point = contact["point"]
            normal = contact["normal"]
            tangent = np.array([-normal[1], normal[0]])
            r = point - body.position

            # 1 normalni impuls
            vn = np.dot(body.point_velocity(r), normal)
            j = (targets[i] - vn) * body.effective_mass(r, normal)
            new_total = max(normal_total[i] + j, 0.0)
            body.apply_impulse((new_total - normal_total[i]) * normal, point)
            normal_total[i] = new_total

            # 2 frikcioni
            vt = np.dot(body.point_velocity(r), tangent)
            j = -vt * body.effective_mass(r, tangent)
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

def collision_with_ground(body, terrain, restitution=0.2, friction = 0.5, iterations = 10):
    if body.is_square():
        contacts = get_contacts_square(body, terrain) + get_contacts_vertices(body, terrain)
    else:
        contacts = get_contacts_circle(body, terrain)
    if not contacts:
        return

    solve_velocity(body, contacts, restitution, friction, iterations)
    solve_position(body, contacts)

#- solve_velocity_pair() – novo.
# solve_position_pair() – novo.
#- collision_between() – novo.

def solve_collisions(bodies, terrain):
    for b in bodies:
        collision_with_ground(b, terrain)