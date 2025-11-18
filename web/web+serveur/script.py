
from motors.controller import Controller
import time

position_robot = {"x": 100, "y": 100}

c = Controller()

mode_auto = False

def move_robot(direction: str):

    global position_robot

    direction = direction.lower()

    if not mode_auto:
        print("Mode manuel : le robot ne bouge pas")
        return

    match direction:
        case 'avant':
            print("Le robot avance")
            c.set_raw_motor_speed(50, 50)
            position_robot["y"] -= 10  
        case 'arriere':
            print("Le robot recule")
            c.set_raw_motor_speed(-50, -50)
            position_robot["y"] += 10
        case 'gauche':
            print("Le robot tourne à gauche")
            c.set_raw_motor_speed(-30, 30)
            position_robot["x"] -= 10
        case 'droite':
            print("Le robot tourne à droite")
            c.set_raw_motor_speed(30, -30)
            position_robot["x"] += 10
        case 'stop':
            print("Stop moteurs")
            c.standby()
        case _:
            print(f"Commande inconnue : {direction}")
            c.standby()


    time.sleep(0.5)
    c.standby()


def changermode(state: bool):
    
    global mode_auto
    mode_auto = state
    if mode_auto:
        print("Mode AUTO activé")
    else:
        print("Mode MANUEL activé")
        c.standby()


