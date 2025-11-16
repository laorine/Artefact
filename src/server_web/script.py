from motors import deplacements
import time

#Maintenant position_robot ne sert plus a rien il suffit de faire robot.get_position()
position_robot = {"x": 100, "y": 100}

try:
    robot = deplacements.Deplacements()
except Exception as e:
    print(f"ERREUR: Impossible d'initialiser le robot. Vérifiez la connexion I2C.")
    print(e)
    exit(1)

# Variable pour suivre le temps du dernier affichage
last_print_time = time.time()

def run_main_loop(current_last_time):
    current_time = time.time()
    if current_time - current_last_time >= 1.0:
        (x, y, angle) = robot.get_position()
        print(f"[Info Odométrie] X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg")
        return current_time # Retourne le nouveau temps de référence
    return current_last_time

# code appelé par le serveur

def move_robot (dir):
    match dir:
        case 'avant': 
            print("le robot avance")
            position_robot["y"] -= 10
            robot.avance(10)
            while robot.is_busy():
                robot.update()
                last_print_time = run_main_loop(last_print_time)
                time.sleep(0.01)
            # Petite pause entre les actions
            time.sleep(2.0)
            last_print_time = time.time() 

        case 'gauche': 
            position_robot["x"] -= 10
            print("le robot va à gauche")

            robot.tourne(90)
            while robot.is_busy():
                robot.update()
                last_print_time = run_main_loop(last_print_time)
                time.sleep(0.01)
            time.sleep(2.0)
            last_print_time = time.time() 

        case 'droite': 
            position_robot["x"] += 10
            print("le robot va à droite")

            robot.tourne(-90)
            while robot.is_busy():
                robot.update()
                last_print_time = run_main_loop(last_print_time)
                time.sleep(0.01)
            time.sleep(2.0)
            last_print_time = time.time() 

        case 'arriere': 
            position_robot["y"] += 10
            print("le robot recule")

            robot.avance(-10)
            while robot.is_busy():
                robot.update()
                last_print_time = run_main_loop(last_print_time)
                time.sleep(0.01)
            time.sleep(2.0)
            last_print_time = time.time()