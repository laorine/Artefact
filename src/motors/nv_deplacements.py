from math import pi
import time

class Deplacements:
    # --- CONSTANTES ---
    NB_TICKS_PAR_TOUR = 3000 
    DIAMETRE = 6.3 
    CIRCONFERANCE_ROUE = DIAMETRE * pi 
    NB_TICKS_PAR_CM = NB_TICKS_PAR_TOUR / CIRCONFERANCE_ROUE 
    DISTANCE_ENTRE_ROUES = 14.9 
    DISTANCE_360_DEGRE = DISTANCE_ENTRE_ROUES * pi 

    # Reglages
    VITESSE_TICKS = 40      
    VITESSE_MIN = 10      
    SEUIL_FREINAGE = 3500  
    KP = 0.5           

    def __init__(self, motor_data):
        self.md = motor_data

        self.is_moving = False 
        self.start_g = 0
        self.start_d = 0
        self.ticks_cible = 0
        self.sens = 1

    def distance_to_ticks(self, distance : float) :
        return int(self.NB_TICKS_PAR_CM * distance)
    
    def stop(self):
        self.is_moving = False       # On arrête le calcul PID
        self.md.set_vitesse(0, 0)    # On coupe les moteurs
        print("STOP D'URGENCE !")

    def avance(self, distance_mm):
        """
        Fait avancer le robot de distance_mm (bloquant).
        Utilise une moyenne des deux encodeurs.
        """
        ticks_cible = self.distance_to_ticks(distance_mm)
      
        start_g, start_d = self.md.get_ticks()
        start_avg = (start_g + start_d) / 2.0
        
        target_absolute = start_avg + ticks_cible
        
        print(f"Départ: {start_avg}, Objectif: {target_absolute} (Distance: {ticks_cible} ticks)")

        while True:
            curr_g, curr_d = self.md.get_ticks()
            curr_avg = (curr_g + curr_d) / 2.0
            
            erreur = target_absolute - curr_avg
            
            if abs(erreur) < 5:
                break

            # Petite pause pour laisser le temps au MotorThread de bosser
            time.sleep(0.05)

        self.md.set_vitesse(0, 0)
        print("Arrivé à destination !")


    def avance_n(self, distance):
        self.ticks_cible = abs(self.distance_to_ticks(distance))
        self.sens = 1 if distance >= 0 else -1
        
        self.start_g, self.start_d = self.md.get_ticks()
        
        print(f"START -> Dist: {distance}cm. Mode Update activé.")
        
        self.is_moving = True

    def update(self):
        if not self.is_moving:
            return

        curr_g, curr_d = self.md.get_ticks()
            
        delta_g = abs(curr_g - self.start_g)
        delta_d = abs(curr_d - self.start_d)

        delta_moyen = (delta_g + delta_d) / 2.0
        ticks_restants = self.ticks_cible - delta_moyen

        if ticks_restants <= 5: 
            self.is_moving = False       
            self.md.set_vitesse(0, 0) 
            print("Arrivée !")
            return 

        """
        erreur_sync = delta_g - delta_d
        correction = int(erreur_sync * self.KP)

        vitesse_base = self.VITESSE_TICKS

        if ticks_restants < self.SEUIL_FREINAGE:
            ratio = ticks_restants / self.SEUIL_FREINAGE
            vitesse_base = int(self.VITESSE_MIN + (self.VITESSE_TICKS - self.VITESSE_MIN) * ratio)

        val_g = vitesse_base - correction
        val_d = vitesse_base + correction
        
        val_g = max(self.VITESSE_MIN, min(val_g, self.VITESSE_TICKS))
        val_d = max(self.VITESSE_MIN, min(val_d, self.VITESSE_TICKS))"""

        #self.md.set_vitesse(int(val_g * self.sens), int(val_d * self.sens))