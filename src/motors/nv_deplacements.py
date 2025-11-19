from math import pi
import time

class Deplacements:
    # --- CONSTANTES ---
    NB_TICKS_PAR_TOUR = 3000 
    DIAMETRE = 6.3 
    CIRCONFERANCE_ROUE = DIAMETRE * pi 
    NB_TICKS_PAR_CM = NB_TICKS_PAR_TOUR / CIRCONFERANCE_ROUE 
    
    VITESSE_TEST = 40

    def __init__(self, motor_data):
        self.md = motor_data

    def distance_to_ticks(self, distance : float) :
        return int(self.NB_TICKS_PAR_CM * distance)

    def avance(self, distance_cm):
        """
        Fonction simple pour le bouton TEST.
        """
        ticks_cible = abs(self.distance_to_ticks(distance_cm))
        sens = 1 if distance_cm >= 0 else -1
        start_g, start_d = self.md.get_ticks()
        
        print(f"TEST AVANCE DE {distance_cm}cm ({ticks_cible} ticks)...")

        vitesse = self.VITESSE_TEST * sens
        self.md.set_vitesse(vitesse, vitesse)

        # 4. Boucle d'attente (BLOQUANTE)
        while True:
            curr_g, curr_d = self.md.get_ticks()
            
            # Distance parcourue depuis le début de la fonction
            delta_g = abs(curr_g - start_g)
            delta_d = abs(curr_d - start_d)
            moyenne = (delta_g + delta_d) / 2.0

            # Si on a dépassé l'objectif, on sort
            if moyenne >= ticks_cible:
                break
            
            time.sleep(0.05)

        # 5. Stop
        self.md.set_vitesse(0, 0)
        print("TEST TERMINÉ")