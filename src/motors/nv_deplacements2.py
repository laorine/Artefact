from math import pi
import time
import threading

class Deplacements:
    # --- CONSTANTES ---
    NB_TICKS_PAR_TOUR = 3000
    DIAMETRE = 6.3
    CIRCONFERANCE_ROUE = DIAMETRE * pi
    NB_TICKS_PAR_CM = NB_TICKS_PAR_TOUR / CIRCONFERANCE_ROUE
   
    DISTANCE_ENTRE_ROUES = 14
    DISTANCE_360_DEGRE = DISTANCE_ENTRE_ROUES * pi
   
    VITESSE_LIN = 40
    VITESSE_T = 35

    def __init__(self, motor_data):
        self.md = motor_data
        self._lock = threading.Lock()   # 🔒 Verrou pour protéger les mouvements moteurs

    def distance_to_ticks(self, distance: float):
        return int(self.NB_TICKS_PAR_CM * distance)

    def angle_to_ticks(self, angle: float):
        distance = (self.DISTANCE_360_DEGRE * angle) / 360.0
        return self.distance_to_ticks(distance)

    def avance(self, distance_cm):
        with self._lock:   # 🔒 Empêche deux mouvements en même temps
            ticks_cible = abs(self.distance_to_ticks(distance_cm))
            sens = 1 if distance_cm >= 0 else -1

            self.md.set_ticks(0, 0)
            time.sleep(0.1)
            start_g, start_d = 0, 0

            print(f"TEST AVANCE DE {distance_cm} cm ({ticks_cible} ticks)")

            vitesse = self.VITESSE_LIN * sens
            self.md.set_vitesse(vitesse, vitesse)

            while True:
                curr_g, curr_d = self.md.get_ticks()

                delta_g = abs(curr_g - start_g)
                delta_d = abs(curr_d - start_d)
                moyenne = (delta_g + delta_d) / 2.0

                print(f"d : {delta_d}")
                print(f"g : {delta_g}")

                if moyenne >= ticks_cible:
                    break
               
                time.sleep(0.05)

            self.md.set_vitesse(0, 0)
            print("Avance fini")

    def tourne(self, angle):
        with self._lock:   # 🔒 Jamais deux rotations/avances en même temps
            ticks_cible = abs(self.angle_to_ticks(angle))
            self.md.set_ticks(0, 0)
            time.sleep(0.1)
            start_g, start_d = 0, 0

            print(f"TEST ANGLE DE {angle} deg ({ticks_cible} ticks)")

            if angle > 0:
                vitesse_droite = self.VITESSE_T
                vitesse_gauche = -self.VITESSE_T
            else:
                vitesse_droite = -self.VITESSE_T
                vitesse_gauche = self.VITESSE_T

            self.md.set_vitesse(vitesse_gauche, vitesse_droite)

            while True:
                curr_g, curr_d = self.md.get_ticks()

                delta_g = abs(curr_g - start_g)
                delta_d = abs(curr_d - start_d)
                moyenne = (delta_g + delta_d) / 2.0

                if moyenne >= ticks_cible:
                    break

                time.sleep(0.05)

            self.md.set_vitesse(0, 0)
            print("Rotation finie")