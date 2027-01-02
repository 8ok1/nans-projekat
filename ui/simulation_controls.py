import pygame

from parameters.params import PARAMS

class SimulationControls:
    def __init__(self, params):
        self.params = params
        self.names = list(PARAMS)
        self.selected = 0
        self.paused = True
        self.reset_requested = False

    @property
    def name(self):
        return self.names[self.selected]

    def on_key(self, key):
        if key == pygame.K_SPACE:
            self.paused = not self.paused
        elif key == pygame.K_r:
            self.reset_requested = True
        elif key in (pygame.K_UP, pygame.K_DOWN):
            step = -1 if key == pygame.K_UP else 1
            self.selected = (self.selected + step) % len(self.names)
        elif key in (pygame.K_LEFT, pygame.K_RIGHT):
            self.params.change(self.name, 1 if key == pygame.K_RIGHT else -1)
            if self.name.endswith("mass"):
                self.reset_requested = True   # masa traži novo vozilo

    def apply(self, vehicle):
        p = self.params
        for i, joint in enumerate(vehicle.joints):
            body = i < 4    # prve 4 opruge spajaju blokove
            joint.k = p.body_k if body else p.wheel_k
            joint.damping = p.body_damping if body else p.wheel_damping
        for motor in vehicle.motors:
            motor.torque = p.motor_torque