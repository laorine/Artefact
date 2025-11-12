position_robot = {"x": 100, "y": 100}

def move_robot(dir):
    match dir:
        case "Avancer":
            position_robot["y"] -= 10
            print("le robot avance")
        case "Reculer":
            position_robot["y"] += 10
            print("le robot recule")
        case "Gauche":
            position_robot["x"] -= 10
            print("le robot va à gauche")
        case "Droite":
            position_robot["x"] += 10
            print("le robot va à droite")
        case "stop":
            print("le robot est à l'arrêt")
        case "Avancer_Droite":
            position_robot["x"] += 10
            position_robot["y"] -= 10
            print("le robot avance en diagonale droite")
        case "Avancer_Gauche":
            position_robot["x"] -= 10
            position_robot["y"] -= 10
            print("le robot avance en diagonale gauche")
        case "Reculer_Droite":
            position_robot["x"] += 10
            position_robot["y"] += 10
            print("le robot recule en diagonale droite")
        case "Reculer_Gauche":
            position_robot["x"] -= 10
            position_robot["y"] += 10
            print("le robot recule en diagonale gauche")
        case _:
            print("Commande inconnue :", dir)