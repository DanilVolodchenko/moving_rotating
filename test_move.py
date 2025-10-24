from typing import cast
from unittest import mock

import pytest

from interfaces import IMovingObj
from dto import Point, Velocity
from move import Move


@pytest.fixture
def moving_mock_obj_without_location() -> IMovingObj:
    class MovingObjWithoutLocation:
        @property
        def velocity(self) -> mock.Mock:
            return mock.Mock()

    return cast(IMovingObj, MovingObjWithoutLocation())


@pytest.fixture
def moving_mock_obj_without_velocity() -> IMovingObj:
    class MovingObjWithoutVelocity:
        @property
        def location(self) -> mock.Mock:
            return mock.Mock()

        @location.setter
        def location(self, new_value: Velocity) -> None:
            self.location = new_value

    return cast(IMovingObj, MovingObjWithoutVelocity())


@pytest.fixture
def moving_mock_obj_without_ability_set_location() -> IMovingObj:
    class MovingObjWithoutAbilitySetLocation:
        def __init__(self):
            self._location = mock.Mock()
            self._location.move_to.return_value = mock.Mock()
            self.velocity = mock.Mock()

        @property
        def location(self):
            return self._location

    return cast(IMovingObj, MovingObjWithoutAbilitySetLocation())


class TestMove:

    def test_move_from_12_5__with_velocity_minus_7_3(self) -> None:
        """Движение объекта с точки 12,5 и скорость -7,3 в точку 5,8."""

        movable_mock_obj = mock.Mock(location=Point(12, 5), velocity=Velocity(-7, 3))

        result_before_move = movable_mock_obj.location
        Move(movable_mock_obj).execute()
        result_after_move = movable_mock_obj.location

        expected_result_before_move = Point(12, 5)
        expected_result_after_move = Point(5, 8)

        assert result_before_move == expected_result_before_move, f'Ожидаемый результат: {expected_result_before_move}, полученный результат: {result_before_move}'
        assert result_after_move == expected_result_after_move, f'Ожидаемый результат: {expected_result_after_move}, полученный результат: {result_after_move}'

    def test_move_obj_without_location(self, moving_mock_obj_without_location: IMovingObj) -> None:
        """Попытка выполнить движение без возможности получения положения в пространстве."""

        with pytest.raises(AttributeError):
            Move(moving_mock_obj_without_location).execute()

    def test_move_obj_without_velocity(self, moving_mock_obj_without_velocity: IMovingObj) -> None:
        """Попытка выполнить движение без возможности получения мгновенной скорости."""

        with pytest.raises(AttributeError):
            Move(moving_mock_obj_without_velocity).execute()

    def test_move_obj_without_set_velocity(self, moving_mock_obj_without_ability_set_location: IMovingObj) -> None:
        """Попытка выполнить движение без возможности изменения положения в пространстве."""

        with pytest.raises(AttributeError):
            Move(moving_mock_obj_without_ability_set_location).execute()
