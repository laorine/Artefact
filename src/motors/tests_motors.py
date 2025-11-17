#! /usr/bin/env python3

import deplacements
import time

print("--- Lancement du script de test ---")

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

try:

    print("\nACTION: Avancer de 10 cm")
    robot.avance(10)
    
    while robot.is_busy():
        robot.update()
        last_print_time = run_main_loop(last_print_time)
        time.sleep(0.01)

    print("--- Action 'avance' terminée ---")
    (x, y, angle) = robot.get_position()
    print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg\n")
    
    # Petite pause entre les actions
    time.sleep(5.0)
    last_print_time = time.time() 

    print("ACTION: Tourner de 90 degrés.")
    robot.tourne(90)
    
    while robot.is_busy():
        robot.update()
        last_print_time = run_main_loop(last_print_time)
        time.sleep(0.01)

    print("--- Action 'tourne' terminée ---")
    (x, y, angle) = robot.get_position()
    print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg\n")
    
    print("\nACTION: Avancer de 100 cm")
    robot.avance(100)
    
    while robot.is_busy():
        robot.update()
        last_print_time = run_main_loop(last_print_time)
        time.sleep(0.01)

    print("--- Action 'avance' terminée ---")
    (x, y, angle) = robot.get_position()
    print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg\n")
    
    # Petite pause entre les actions
    time.sleep(5.0)
    last_print_time = time.time() 

    print("ACTION: Tourner de 360 degrés.")
    robot.tourne(360)
    
    while robot.is_busy():
        robot.update()
        last_print_time = run_main_loop(last_print_time)
        time.sleep(0.01)

    print("--- Action 'tourne' terminée ---")
    (x, y, angle) = robot.get_position()
    print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg\n")

    # Petite pause entre les actions
    time.sleep(5.0)
    last_print_time = time.time() 

    print("\nACTION: Avancer de -100 cm")
    robot.avance(-100)
    
    while robot.is_busy():
        robot.update()
        last_print_time = run_main_loop(last_print_time)
        time.sleep(0.01)

    print("--- Action 'avance' terminée ---")
    (x, y, angle) = robot.get_position()
    print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg\n")
    
    # Petite pause entre les actions
    time.sleep(5.0)
    last_print_time = time.time() 

    print("ACTION: Tourner de -360 degrés.")
    robot.tourne(-360)
    
    while robot.is_busy():
        robot.update()
        last_print_time = run_main_loop(last_print_time)
        time.sleep(0.01)

    print("--- Action 'tourne' terminée ---")
    (x, y, angle) = robot.get_position()
    print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg\n")

    print("--- Script de test terminé ---")

except KeyboardInterrupt:
    # Permet d'arrêter le script proprement avec Ctrl+C
    print("\nArrêt manuel demandé.")
except Exception as e:
    print(f"\nERREUR INATTENDUE pendant l'exécution: {e}")
finally:
    robot.standby()
    print("Moteurs arrêtés. Fin du programme.")
