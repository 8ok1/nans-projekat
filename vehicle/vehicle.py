from physics.joints import SpringJoint


class Vehicle:
    def __init__(self, modules = None, wheels=None, joints=None):
        self.modules = modules if modules else []
        self.wheels = wheels if wheels else []
        self.joints = joints if joints else []

    def build(self):
        for i in range(0,len(self.modules), 2):
            self.joints.append(SpringJoint(self.modules[i], self.modules[i+1]))

