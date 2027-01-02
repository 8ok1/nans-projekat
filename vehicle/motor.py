
class Motor:
    def __init__(self, wheel, chassis, torque=0.5):
        self.wheel = wheel
        self.chassis = chassis
        self.torque = torque
        self.enabled = False
        self.direction = 0

    def apply(self):
        if self.direction == 0:
            return

        torque = self.torque * self.direction

        self.wheel.apply_torque(torque)
        self.chassis.apply_torque(-torque)
