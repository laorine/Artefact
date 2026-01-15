#! /usr/bin/env python3

from mouvements import *
import time
from math import pi

print("Tests moteurs ")

try:
    robot = Deplacements()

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

    val_facteur_neg = input("Entrez lle facteur neg (Enter pour garder defaut ici 0.98) : ")
    if val_facteur_neg:
        robot.CORRECTION_ROTATION_NEG = float(val_facteur_neg)
        print(f"Nouveau CORRECTION_ROTATION_NEG : {robot.CORRECTION_ROTATION_NEG}")

    val_facteur_pos = input("Entrez lle facteur pos (Enter pour garder defaut ici 0.98) : ")
    if val_facteur_pos:
        robot.CORRECTION_ROTATION_POS = float(val_facteur_pos)
        print(f"Nouveau CORRECTION_ROTATION_POS : {robot.CORRECTION_ROTATION_POS}")

except Exception as e:
    print(e)
    exit(1)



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
      
                
                time.sleep(1)
                
                (x, y, angle) = robot.get_position()
                print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg")

                
            except ValueError:
                print("Erreur: Entrez un nombre valide.")

        elif choix == 'T':
            try:
                deg = float(input("Angle (degres) : "))
                print(f"\nACTION: Tourner de {deg} degrés")
                robot.tourne(deg)

                time.sleep(1)

                (x, y, angle) = robot.get_position()
                print(f"Position finale: X={x:.2f}cm, Y={y:.2f}cm, Angle={angle:.2f}deg")


            except ValueError:
                print("Erreur: Entrez un nombre valide.")


    print("Fin test")

except KeyboardInterrupt:
    # Permet d'arrêter le script proprement avec Ctrl+C
    print("\nArrêt manuel demandé.")
except Exception as e:
    print(f"\nERREUR INATTENDUE pendant l'exécution: {e}")
finally:
    robot.hard_stop()
    print("Moteurs arrêtés. Fin du programme.")
