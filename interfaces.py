import abc

from dto import Point, Velocity, Degree, Radian


class IMovingObj(abc.ABC):
    """Интерфейс для движущихся объектов."""

    @property
    @abc.abstractmethod
    def location(self) -> Point:
        """Возвращает местоположение объекта."""

    @location.setter
    @abc.abstractmethod
    def location(self, new_location: Point) -> None:
        """Изменяет местоположение объекта на новое."""

    @property
    @abc.abstractmethod
    def velocity(self) -> Velocity:
        """Возвращает скорость объекта."""


class IRotatingObj(abc.ABC):
    """Интерфейс для поворачивающихся объектов."""

    @property
    @abc.abstractmethod
    def angle(self) -> Degree:
        """Возвращает угол."""

    @angle.setter
    @abc.abstractmethod
    def angle(self, new_value: Radian) -> None:
        """Переопределяет угол."""

    @property
    @abc.abstractmethod
    def angular_velocity(self) -> Degree:
        """Возвращает угловую скорость."""
