#! /usr/bin/env python3

from motors.deplacements_v2 import *
import time
from math import pi
from manager.motor_manager import *

print("Tests moteurs ")
data_motors = MotorData()
try:
    robot = Deplacements(data_motors)

    print(f"\nValeurs actuelles : Ticks={robot.NB_TICKS_PAR_TOUR}, Ecartement={robot.DISTANCE_ENTRE_ROUES}")

    val_ticks = input("Entrez le nb_ticks_par_tour (Enter pour garder defaut) : ")
    if val_ticks:
        robot.NB_TICKS_PAR_TOUR = int(val_ticks)
        robot.NB_TICKS_PAR_CM = robot.NB_TICKS_PAR_TOUR / robot.CIRCONFERANCE_ROUE
        print(f"Nouveau NB_TICKS_PAR_CM : {robot.NB_TICKS_PAR_CM}")

    val_dist = input("Entrez la DISTANCE_ENTRE_ROUES en cm (Enter pour garder defaut) : ")
    if val_dist:
        robot.DISTANCE_ENTRE_ROUES = float(val_dist)
        robot.DISTANCE_360_DEGRE = robot.DISTANCE_ENTRE_ROUES * pi
        print(f"Nouveau DISTANCE_360_DEGRE : {robot.DISTANCE_360_DEGRE}")
except Exception as e:
    print(f"ERREUR: Impossible d'initialiser le robot. Vérifiez la connexion I2C.")
    print(e)
    exit(1)

# Variable pour suivre le temps du dernier affichage
last_print_time = time.time()

def run_main_loop(current_last_time):
    current_time = time.time()
    if current_time - current_last_time >= 3.0: #afficher toutes les 3 secondes
        (x, y, angle) = robot.get_position()
        print(f"[Info Odométrie] X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg")
        return current_time
    return current_last_time

try:
    while True:
        print("A - Avancer")
        print("T - Tourner")
        print("Q - Quitter")
        choix = input("Votre choix : ").upper()


        if choix == 'Q':
            break

        elif choix == 'A':
            try:
                dist = float(input("Distance (cm) : "))
                print(f"\nACTION: Avancer de {dist} cm")
                robot.avance(dist)
      
                while robot.is_busy():
                    robot.update()
                    last_print_time = run_main_loop(last_print_time)
                    time.sleep(0.01)
                
                print("--- Action terminée ---")
                (x, y, angle) = robot.get_position()
                print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg")

                # Petite pause entre les actions
                time.sleep(5.0)
                last_print_time = time.time() 
                
            except ValueError:
                print("Erreur: Entrez un nombre valide.")

        elif choix == 'T':
            try:
                deg = float(input("Angle (degres) : "))
                print(f"\nACTION: Tourner de {deg} degrés")
                robot.tourne(deg)
                
                while robot.is_busy():
                    robot.update()
                    last_print_time = run_main_loop(last_print_time)
                    time.sleep(0.01)

                print("--- Action terminée ---")
                (x, y, angle) = robot.get_position()
                print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg")

                # Petite pause entre les actions
                time.sleep(5.0)
                last_print_time = time.time() 

            except ValueError:
                print("Erreur: Entrez un nombre valide.")


    print("Fin test")

except KeyboardInterrupt:
    # Permet d'arrêter le script proprement avec Ctrl+C
    print("\nArrêt manuel demandé.")
except Exception as e:
    print(f"\nERREUR INATTENDUE pendant l'exécution: {e}")
finally:
    robot.standby()
    print("Moteurs arrêtés. Fin du programme.")
