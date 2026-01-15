
from mouvements import *

if __name__ == "__main__":
    robot = Deplacements()
    try:
        print("Le robot avance de 20 cm")
        robot.avance(20)
        time.sleep(2)
        print("Le robot tourne de 90 deg")
        robot.tourne(90)
        time.sleep(2)
        print("Le robot recule de 20 cm")
        robot.avance(-20)
        time.sleep(1)
        print("Le robot tourne de -360 deg")
        robot.tourne(-360)
    except KeyboardInterrupt:
        robot.hard_stop()
        print("Arrêt urgence")