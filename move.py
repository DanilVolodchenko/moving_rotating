

from interfaces import IMovingObj




class Move:
    """Класс для выполнения движения."""

    def __init__(self, obj: IMovingObj) -> None:
        self.obj = obj

    def execute(self) -> None:
        self.obj.location = self.obj.location.move_to(self.obj.velocity)
















