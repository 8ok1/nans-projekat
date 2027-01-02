"""Test slobodnog pada."""
from evaluation.utils import *


def main():
    height, duration = 100.0, 3.0
    force = lambda b: np.array([0.0, -b.mass * G])
    rows = []
    for name, step in METHODS.items():
        for dt in DTS:
            args = (step, 0.0, height, force, dt, duration)
            t, pos, vel = simulate(*args)
            energy = vel[:, 1]**2 / 2 + G * pos[:, 1]
            rows.append({
                "metod": name, "dt": dt,
                "max_greska_polozaja": np.abs(pos[:, 1] - (height - G * t**2 / 2)).max(),
                "max_greska_brzine": np.abs(vel[:, 1] + G * t).max(),
                "rel_promena_energije": (energy[-1] - energy[0]) / energy[0],
                "vreme_ms": runtime_ms(*args),
            })
    save_table("slobodan_pad", rows)
    plot_vs_dt("pad_greska.png", rows, "max_greska_polozaja", "Slobodan pad")
    plot_vs_dt("pad_energija.png", rows, "rel_promena_energije", "Slobodan pad")
    plot_vs_dt("pad_vreme.png", rows, "vreme_ms", "Slobodan pad")


if __name__ == "__main__":
    main()