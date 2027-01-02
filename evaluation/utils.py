"""Zajednicke funkcije za testove."""
import csv
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sys

from physics.integrators import explicit_euler, rk4, symplectic_euler
from physics.rigid_body import RigidBody

OUT = Path("results") / Path(sys.argv[0]).stem
G = 9.81
DTS = [1 / 30, 1 / 60, 1 / 120, 1 / 240, 1 / 480]
METHODS = {"eksplicitni": explicit_euler,
           "simplekticki": symplectic_euler,
           "RK4": rk4}

def simulate(step, x0, y0, force, dt, duration):
    """Jedno telo pod silom force(body). Vraca t, polozaje i brzine."""
    body = RigidBody(x0, y0, mass=1.0, radius=0.5)

    def compute(bodies):
        bodies[0].force += force(bodies[0])

    n = round(duration / dt)
    pos, vel = np.empty((n + 1, 2)), np.empty((n + 1, 2))
    pos[0], vel[0] = body.position, body.velocity
    for i in range(n):
        step([body], dt, compute, lambda bodies: None)
        pos[i + 1], vel[i + 1] = body.position, body.velocity
    return np.arange(n + 1) * dt, pos, vel

def runtime_ms(*args, repeats=5):
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        simulate(*args)
        times.append(time.perf_counter() - start)
    return min(times) * 1000

def save_table(name, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    plt.savefig(OUT / Path(name).name, dpi=150)
    with open(OUT / f"{name}.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"\n=== {name} ===")
    print(" | ".join(rows[0].keys()))
    for row in rows:
        print(" | ".join(v if isinstance(v, str) else f"{v:.5g}" for v in row.values()))

def save_plot(filename, title, xlabel, ylabel):
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, alpha=0.3)
    plt.legend()
    OUT.mkdir(parents=True, exist_ok=True)
    plt.savefig(OUT / Path(filename).name, dpi=150)
    plt.close()

def plot_vs_dt(filename, rows, key, title):
    for name in METHODS:
        part = [r for r in rows if r["metod"] == name]
        plt.loglog([r["dt"] for r in part],
                   [max(abs(r[key]), 1e-16) for r in part], "o-", label=name)
    save_plot(filename, title, "dt [s]", key)