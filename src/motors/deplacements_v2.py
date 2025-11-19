from math import pi
import time
# On importe directement le contrôleur hardware
from controller import Controller 

class DeplacementsLocal:
    # --- CONSTANTES ---
    NB_TICKS_PAR_TOUR = 3400 
    DIAMETRE = 6.3 
    CIRCONFERANCE_ROUE = DIAMETRE * pi 
    NB_TICKS_PAR_CM = NB_TICKS_PAR_TOUR / CIRCONFERANCE_ROUE
    
    DISTANCE_ENTRE_ROUES = 14.5
    DISTANCE_360_DEGRE = DISTANCE_ENTRE_ROUES * pi 
    
    VITESSE_LIN = 40
    VITESSE_T = 25
    VITESSE_MIN = 10
    VITESSE_MAX = 40

    KP = 0.5

    def __init__(self):
        self.c = Controller()
        self.rel = self.c.new_relative()
        self.c.set_motor_shutdown_timeout(5) 
        
        # Compteurs internes 
        self.ticks_g_total = 0
        self.ticks_d_total = 0

    def distance_to_ticks(self, distance : float) :
        return int(self.NB_TICKS_PAR_CM * distance)
    
    def angle_to_ticks(self, angle : float):
        distance = (self.DISTANCE_360_DEGRE* angle)/360.0
        return self.distance_to_ticks(distance)
    
    def reset_encoders(self):
        self.c.get_relative_encoder_ticks(self.rel)
        self.ticks_g_total = 0
        self.ticks_d_total = 0
        time.sleep(0.1)

    def update_encoders(self):
        dg, dd = self.c.get_relative_encoder_ticks(self.rel)
        self.ticks_g_total += dg
        self.ticks_d_total += dd
        return self.ticks_g_total, self.ticks_d_total


    def avance(self, distance_cm):
        ticks_cible = abs(self.distance_to_ticks(distance_cm))
        sens = 1 if distance_cm >= 0 else -1
        
        self.reset_encoders()
        
        print(f"AVANCE DE {distance_cm}cm ({ticks_cible} ticks)")

        while True:
            curr_g, curr_d = self.update_encoders()
            
            delta_g = abs(curr_g)
            delta_d = abs(curr_d)
            
            print(f"d : {delta_d} | g : {delta_g}")
            
            moyenne = (delta_g + delta_d) / 2.0

            if moyenne >= ticks_cible:
                break

            erreur = delta_g - delta_d

            correction = erreur * self.KP
            vg = self.VITESSE_LIN - correction
            vd = self.VITESSE_LIN + correction

            vg = max(self.VITESSE_MIN, min(vg, self.VITESSE_MAX))
            vd = max(self.VITESSE_MIN, min(vd, self.VITESSE_MAX))

            self.c.set_raw_motor_speed(int(vg * sens), int(vd * sens))
            
            time.sleep(0.05)

        self.c.set_raw_motor_speed(0, 0)
        self.c.set_motor_shutdown_timeout(0.2)
        print("Avance fini")

    def tourne(self, angle):
        ticks_cible = abs(self.angle_to_ticks(angle))
        
        self.reset_encoders()
        
        print(f"TEST ANGLE DE {angle} deg ({ticks_cible} ticks)")

        if angle > 0: 
            vitesse_droite = self.VITESSE_T
            vitesse_gauche = -self.VITESSE_T
        else :
            vitesse_droite = - self.VITESSE_T
            vitesse_gauche = self.VITESSE_T
   
        self.c.set_raw_motor_speed(vitesse_gauche, vitesse_droite)

        while True:
            curr_g, curr_d = self.update_encoders()
            
            delta_g = abs(curr_g)
            delta_d = abs(curr_d)
            moyenne = (delta_g + delta_d) / 2.0

            if moyenne >= ticks_cible:
                break
            
            time.sleep(0.05)

        self.c.set_raw_motor_speed(0, 0)
        print("Rotation fini")

if __name__ == "__main__":
    
    robot = DeplacementsLocal()
    
    try:
        robot.avance(20) # Avance de 20cm
        time.sleep(1)
        robot.tourne(90) # Tourne de 90 deg
        time.sleep(1)
        robot.avance(-50) # Avance de 20cm
        time.sleep(1)
        robot.tourne(-360) # Tourne de 90 deg
    except KeyboardInterrupt:
        robot.c.set_raw_motor_speed(0, 0)
        print("Arrêt d'urgence")