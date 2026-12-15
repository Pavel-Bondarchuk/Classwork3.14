from robot_logic import get_robot_status
from robot_logic import can_start_mission
import pytest

def test_robot_is_ready():
    result = get_robot_status(100)
    assert result == "Готов к миссии"

def test_robot_is_ready_with_21():
    result = get_robot_status(21)
    assert result == "Готов к миссии"

def test_robot_is_ready_with_20():
    result = get_robot_status(20)
    assert result == "Нужна зарядка"

def test_robot_is_ready_with_0():
    result = get_robot_status(0)
    assert result == "Нужна зарядка"

def test_negative_battery_raises_error():
    with pytest.raises(ValueError):
        get_robot_status(-1)

@pytest.mark.parametrize(
    "battery, expected",
    [
        (1, "Нужна зарядка"),
        (5, "Нужна зарядка"),
        (10, "Нужна зарядка"),
        (15, "Нужна зарядка"),
        (30, "Готов к миссии"),
        (50, "Готов к миссии"),
        (70, "Готов к миссии"),
        (90, "Готов к миссии")
    ]
)

def test_check_battery(battery, expected):
    assert get_robot_status(battery) == expected

def test_check_start_mission():
    result = can_start_mission(80, 30)
    assert result == True

def test_check_start_mission_with_21_and_20():
    result = can_start_mission(21, 20)
    assert result == True

def test_check_start_mission_with_20_and_10():
    result = can_start_mission(20, 10)
    assert result == False

def test_check_start_mission_with_50_and_70():
    result = can_start_mission(50, 70)
    assert result == False

def test_check_start_mission_with_0_and_1():
    result = can_start_mission(0, 1)
    assert result == False

def test_check_battery_in_mission():
    with pytest.raises(ValueError):
        can_start_mission(-1, 10)

def test_check_task_energy_in_mission():
    with pytest.raises(ValueError):
        can_start_mission(50, 0)