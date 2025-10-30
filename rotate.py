from interfaces import IRotatingObj


class Rotate:
    def __init__(self, obj: IRotatingObj) -> None:
        self.obj = obj

    def execute(self) -> None:
        self.obj.angle = self.obj.angle + self.obj.angular_velocity
