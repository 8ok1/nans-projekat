class Vehicle:
    def __init__(self, modules=None, wheels=None, joints=None):
        self.modules = modules if modules is not None else []
        self.wheels = wheels if wheels is not None else []
        self.joints = joints if joints is not None else []

    def bodies(self):
        return self.modules + self.wheels

    def apply_forces(self):
        for joint in self.joints:
            joint.apply()