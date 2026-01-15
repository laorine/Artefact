import sys
import time
from mouvements import *

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Nb arguments invalide")
        sys.exit(1)

    try:
        distance_N = float(sys.argv[1])
        angle_K = float(sys.argv[2])
    except ValueError:
        print("Erreur: N et K doivent être des nombres.")
        sys.exit(1)

    robot = Deplacements()

    try:
        
        print(f"Le robot avance de {distance_N} cm")
        robot.avance(distance_N)
        
        time.sleep(3)

        print(f"Le robot tourne de {angle_K} deg")
        robot.tourne(angle_K)


    except KeyboardInterrupt:
        robot.hard_stop()
        print("\nArrêt d'urgence déclenché.")
    except Exception as e:
        print(f"Erreur lors du déplacement : {e}")