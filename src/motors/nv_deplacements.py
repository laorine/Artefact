from math import pi
import time

class Deplacements:
    # --- CONSTANTES ---
    NB_TICKS_PAR_TOUR = 3000 
    DIAMETRE_D = 6.3 
    CIRCONFERANCE_ROUE_D = DIAMETRE_D * pi 
    NB_TICKS_PAR_CM_D = NB_TICKS_PAR_TOUR / CIRCONFERANCE_ROUE_D 

    DIAMETRE_G = 6
    CIRCONFERANCE_ROUE_G = DIAMETRE_G * pi 
    NB_TICKS_PAR_CM_G = NB_TICKS_PAR_TOUR / CIRCONFERANCE_ROUE_G 

    DISTANCE_ENTRE_ROUES = 14 
    DISTANCE_360_DEGRE = DISTANCE_ENTRE_ROUES * pi 
    
    VITESSE_LIN = 30
    VITESSE_T = 20

    def __init__(self, motor_data):
        self.md = motor_data

    def distance_to_ticks(self, distance : float) :
        return int(self.NB_TICKS_PAR_CM * distance)
    
    def angle_to_ticks(self, angle : float):
        distance = (self.DISTANCE_360_DEGRE* angle)/360.0
        return self.distance_to_ticks(distance)

    def avance(self, distance_cm):
        ticks_cible = abs(self.distance_to_ticks(distance_cm))
        sens = 1 if distance_cm >= 0 else -1
        start_g, start_d = self.md.get_ticks()
        
        print(f"TEST AVANCE DE {distance_cm}cm ({ticks_cible} ticks)")

        vitesse = self.VITESSE_LIN * sens
        self.md.set_vitesse(vitesse, vitesse)

        while True:
            curr_g, curr_d = self.md.get_ticks()
            
            # Distance parcourue depuis le début de la fonction
            delta_g = abs(curr_g - start_g)
            delta_d = abs(curr_d - start_d)
            moyenne = (delta_g + delta_d) / 2.0

            if moyenne >= ticks_cible:
                break
            
            time.sleep(0.05)

        self.md.set_vitesse(0, 0)
        print("Avance fini")

    def tourne(self, angle):
        ticks_cible = abs(self.angle_to_ticks(angle))
        start_g, start_d = self.md.get_ticks()
        
        print(f"TEST ANGLE DE {angle}cm ({ticks_cible} ticks)")

        if angle > 0: 
            vitesse_droite = self.VITESSE_T
            vitesse_gauche = -self.VITESSE_T
        else :
            vitesse_droite = - self.VITESSE_T
            vitesse_gauche = self.VITESSE_T
   
        self.md.set_vitesse(vitesse_gauche, vitesse_droite)

        while True:
            curr_g, curr_d = self.md.get_ticks()
            
            # Distance parcourue depuis le début de la fonction
            delta_g = abs(curr_g - start_g)
            delta_d = abs(curr_d - start_d)
            moyenne = (delta_g + delta_d) / 2.0

            if moyenne >= ticks_cible:
                break
            
            time.sleep(0.05)

        self.md.set_vitesse(0, 0)
        print("Avance fini")