from typing import cast
from unittest import mock

import pytest

from interfaces import IRotatingObj
from rotate import Rotate


@pytest.fixture
def rotating_mock_obj_without_angle() -> IRotatingObj:
    class RotatingObjWithoutAngle:
        @property
        def angular_velocity(self) -> mock.Mock:
            return mock.Mock()

    return cast(IRotatingObj, RotatingObjWithoutAngle())


@pytest.fixture
def rotating_mock_obj_without_angular_velocity() -> IRotatingObj:
    class RotatingObjWithoutAngularVelocity:
        @property
        def angle(self) -> mock.Mock:
            return mock.Mock()

        @angle.setter
        def angle(self, new_value: IRotatingObj) -> None:
            self.angle = new_value

    return cast(IRotatingObj, RotatingObjWithoutAngularVelocity())


@pytest.fixture
def rotating_mock_obj_without_ability_set_angle() -> IRotatingObj:
    class RotatingObjWithoutAbilitySetAngle:
        def __init__(self):
            self._angle = mock.Mock()
            self.angle_velocity = mock.Mock()

        @property
        def angle(self):
            return self._angle

    return cast(IRotatingObj, RotatingObjWithoutAbilitySetAngle())


class TestRotate:

    def test_rotate_from_23_degree__to_34_point_5_degree(self) -> None:
        """Поворот объекта с 23 градусов на 34.5 градуса."""

        rotating_mock_obj = mock.Mock()
        rotating_mock_obj.angle = 23
        rotating_mock_obj.angular_velocity = 11.5

        result_before_rotate = rotating_mock_obj.angle
        Rotate(rotating_mock_obj).execute()
        result_after_rotate = rotating_mock_obj.angle

        expected_result_before_rotate = 23
        expected_result_after_rotate = 34.5

        assert result_before_rotate == expected_result_before_rotate, f'Ожидаемый результат: {expected_result_before_rotate}, полученный результат: {result_before_rotate}'
        assert result_after_rotate == expected_result_after_rotate, f'Ожидаемый результат: {expected_result_after_rotate}, полученный результат: {result_after_rotate}'

    def test_rotate_obj_without_location(self, rotating_mock_obj_without_angle: IRotatingObj) -> None:
        """Попытка выполнить поворот без возможности получения угла."""

        with pytest.raises(AttributeError):
            Rotate(rotating_mock_obj_without_angle).execute()

    def test_rotate_obj_without_velocity(self, rotating_mock_obj_without_angular_velocity: IRotatingObj) -> None:
        """Попытка выполнить поворот без возможности получения угловой скорости."""

        with pytest.raises(AttributeError):
            Rotate(rotating_mock_obj_without_angular_velocity).execute()

    def test_rotate_obj_without_set_velocity(self, rotating_mock_obj_without_ability_set_angle: IRotatingObj) -> None:
        """Попытка выполнить поворот без возможности изменения угла."""

        with pytest.raises(AttributeError):
            Rotate(rotating_mock_obj_without_ability_set_angle).execute()
