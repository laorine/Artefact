
position_robot = {"x": 0, "y": 0}


# code appelé par le serveur

def move_robot (dir):
    match dir:
        case 'avant': 
            print("le robot avance")
            position_robot["x"] += 10
        case 'gauche': 
            position_robot["y"] += 10
            print("le robot va à gauche")
        case 'droite': 
            position_robot["y"] -= 10
            print("le robot va à droite")
        case 'arriere': 
            position_robot["x"] -= 10
            print("le robot recule")