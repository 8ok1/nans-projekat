# ime: [početna vrednost, min, max, korak]
PARAMS = {
    "body_mass":     [0.8, 0.2, 5.0, 0.1],
    "wheel_mass":    [1.0, 0.2, 5.0, 0.1],
    "body_k":        [600.0, 100.0, 1500.0, 50.0],
    "body_damping":  [15.0, 0.0, 60.0, 1.0],
    "wheel_k":       [200.0, 50.0, 600.0, 25.0],
    "wheel_damping": [12.0, 0.0, 40.0, 1.0],
    "friction":      [0.8, 0.0, 2.0, 0.1],
    "motor_torque":  [2.0, 0.0, 10.0, 0.25],
    "dt_hz":         [240, 60, 480, 30],    # dt = 1 / dt_hz
}

class Params:
    def __init__(self):
        for name, (value, *_) in PARAMS.items():
            setattr(self, name, value)

    @property
    def dt(self):
        return 1 / self.dt_hz

    def change(self, name, direction):
        _, low, high, step = PARAMS[name]
        value = getattr(self, name) + direction * step
        setattr(self, name, round(min(max(value, low), high), 3))