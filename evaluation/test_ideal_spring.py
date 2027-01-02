"""Test idealne opruge."""

from evaluation.utils import *


def period_of(t, x):
    i = np.where((x[:-1] < 0) & (x[1:] >= 0))[0]
    zeros = t[i] - x[i] * (t[i + 1] - t[i]) / (x[i + 1] - x[i])
    return np.diff(zeros).mean()


def main():
    k, A, duration = 100.0, 1.0, 10.0
    w = np.sqrt(k)                      # masa je 1 kg
    T, E0 = 2 * np.pi / w, k * A**2 / 2
    force = lambda b: np.array([-k * b.position[0], 0.0])
    rows, curves = [], {}
    for name, step in METHODS.items():
        for dt in DTS:
            args = (step, A, 0.0, force, dt, duration)
            t, pos, vel = simulate(*args)
            x = pos[:, 0]
            energy = vel[:, 0]**2 / 2 + k * x**2 / 2
            rows.append({
                "metod": name, "dt": dt,
                "max_greska_polozaja": np.abs(x - A * np.cos(w * t)).max(),
                "period": period_of(t, x), "period_teorija": T,
                "amplituda": np.abs(x[t >= duration - T]).max(), "amplituda_teorija": A,
                "rel_promena_energije": (energy - E0)[np.abs(energy - E0).argmax()] / E0,
                "vreme_ms": runtime_ms(*args),
            })
            if dt == 1 / 60:
                curves[name] = (t, x, energy)
    save_table("opruga", rows)
    plot_vs_dt("opruga_greska.png", rows, "max_greska_polozaja", "Opruga")
    plot_vs_dt("opruga_energija.png", rows, "rel_promena_energije", "Opruga")
    plot_vs_dt("opruga_vreme.png", rows, "vreme_ms", "Opruga")

    for name, (t, x, _) in curves.items():
        plt.plot(t, x, label=name)
    save_plot("opruga_polozaj.png", "Opruga, dt = 1/60", "t [s]", "x [m]")

    for name, (t, _, energy) in curves.items():
        plt.semilogy(t, energy, label=name)
    save_plot("opruga_energija_t.png", "Opruga, dt = 1/60", "t [s]", "E [J]")


if __name__ == "__main__":
    main()