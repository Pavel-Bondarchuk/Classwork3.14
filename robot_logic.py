def get_robot_status(battery):
    if battery < 0 or battery > 100:
        raise ValueError("Заряд батареи должен быть от 0 до 100!")
    if battery <= 20:
        return "Нужна зарядка"
    return "Готов к миссии"

'''
def can_start_mission(battery, task_energy):
    if battery > 20:
        if task_energy <= battery:
            return True
        else:
            return False
    elif battery < 0 or battery > 100:
        raise ValueError("Заряд батареи должен быть от 0 до 100!")
    elif task_energy <= 0 or task_energy > 100:
        raise ValueError("Энергия миссии должна быть от 1 до 100!")
    else:
        return False
'''

def can_start_mission(battery, task_energy):
    if battery < 0 or battery > 100:
        raise ValueError("Заряд батареи должен быть от 0 до 100!")
    if task_energy <= 0 or task_energy > 100:
        raise ValueError("Энергия миссии должна быть от 1 до 100!")
    return battery > 20 and task_energy <= battery