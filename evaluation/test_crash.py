"""Test sudara sa nepokretnom podlogom (diskretna detekcija)."""

from environment.terrain import Terrain
from evaluation.utils import *
from physics.collision import solve_collisions


def drop(height, dt, terrain):
    body = RigidBody(0.0, 1.5 + height, mass=1.0, radius=0.5)
    result = {}

    def gravity(bodies):
        bodies[0].force += np.array([0.0, -bodies[0].mass * G])

    def contacts(bodies):
        before = body.velocity[1]
        penetration = 1.5 - body.position[1]
        solve_collisions(bodies, terrain)
        after = body.velocity[1]
        if not result and before < 0 and after - before > 1e-9:
            result.update({
                "visina": height, "dt": dt,
                "v_pre": before, "v_posle": after,
                "e_izmereno": max(after, 0.0) / -before,
                "greska_brzine_udara": abs(-before - np.sqrt(2 * G * height)),
                "prodiranje": penetration,
            })

    for _ in range(round(3.0 / dt)):
        symplectic_euler([body], dt, gravity, contacts)
        if result:
            break
    return result


def main():
    terrain = Terrain([(-5, 1), (5, 1)])
    heights = [0.005, 0.5, 2.0, 5.0]
    rows = [drop(h, dt, terrain) for h in heights for dt in DTS]
    save_table("sudar", rows)
    for key, filename in [("prodiranje", "test_crash/sudar_prodiranje.png"),
                          ("e_izmereno", "test_crash/sudar_restitucija.png")]:
        for height in heights:
            part = [r for r in rows if r["visina"] == height]
            plt.semilogx([r["dt"] for r in part], [r[key] for r in part],
                         "o-", label=f"h = {height} m")
        save_plot(filename, "Diskretni sudari", "dt [s]", key)


if __name__ == "__main__":
    main()