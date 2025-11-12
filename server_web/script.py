from motors.checkwiring import check_procedure

position_robot = {"x": 100, "y": 100}


# code appelé par le serveur

def move_robot (dir):
    match dir:
        case 'avant': 
            print("le robot avance")
            position_robot["y"] -= 10
            check_procedure()
        case 'gauche': 
            position_robot["x"] -= 10
            print("le robot va à gauche")
        case 'droite': 
            position_robot["x"] += 10
            print("le robot va à droite")
        case 'arriere': 
            position_robot["y"] += 10
            print("le robot recule")