#! /usr/bin/env python3

from motors.controller import *
import time
from math import pi, cos, sin, radians, degrees, copysign

class Deplacements :

    NB_TICKS_PAR_TOUR = 2684 #theorie : 120=nb tour axe moteur par tour de roue * 8=nb impulsions pour chaque tour d'axe (3850)
    DIAMETRE = 6.3 #(cm) A preciser avec tests
    CIRCONFERANCE_ROUE = DIAMETRE * pi # environ 19.8 cm
    NB_TICKS_PAR_CM = NB_TICKS_PAR_TOUR / CIRCONFERANCE_ROUE # environ 155.55
    VITESSE_TICKS = 40

    DISTANCE_ENTRE_ROUES = 14 #(cm) A preciser
    DISTANCE_360_DEGRE = DISTANCE_ENTRE_ROUES * pi # environ 46.9 cm

    #Initialisation de la carte moteur
    def __init__ (self) :
        print("Initialisation du contrôleur moteur...")
        self.c = Controller()

        #On initialise la position
        self.x = 0 #cm
        self.y = 0 #cm
        self.angle=0 #degre
        self.etat = "NEUTRE" # NEUTRE, AVANCE, TOURNE

        #objectif d'un deplacement
        self.ticks_gauche = 0
        self.ticks_droite = 0
        #deja parcourru lors d'un deplacement
        self.ticks_parcourus_gauche = 0
        self.ticks_parcourus_droite = 0

        self.rel = self.c.new_relative()

        self.vitesse_droite = self.VITESSE_TICKS
        self.vitesse_gauche = self.VITESSE_TICKS

        #On met les moteurs a l'arret au demarrage
        self.c.set_motor_shutdown_timeout(5)
        self.standby()
        print("Moteurs initialisé.")
    
    #Renvoie nb ticks par roue pour parcourir une distance
    def distance_to_ticks(self, distance : float) :
        return self.NB_TICKS_PAR_CM * distance
    
    def angle_to_ticks(self, angle : float):
        distance = (self.DISTANCE_360_DEGRE* angle)/360.0
        return self.distance_to_ticks(distance)

    # distance (cm) -> avance en ligne droite
    def avance(self, distance : float) :
        if self.etat != "NEUTRE" :
            print("Action 'avance' ignorée (déjà en mouvement)")
            return
        
        nb_ticks = self.distance_to_ticks(distance)

        if distance > 0 :
            self.vitesse_droite = self.VITESSE_TICKS
            self.vitesse_gauche = self.VITESSE_TICKS
        else :
            self.vitesse_droite = -self.VITESSE_TICKS
            self.vitesse_gauche = -self.VITESSE_TICKS
        
        print(f"On avance de {distance} cm")
        self.etat = "AVANCE"

        self.debut_mvt(nb_ticks, nb_ticks)

    # angle en degre
    def tourne(self, angle : float) :
        if self.etat != "NEUTRE" :
            print("Action 'tourne' ignorée (déjà en mouvement)")
            return
        
        nb_ticks = self.angle_to_ticks(angle)

        #Si on tourne a gauche (sens trigo, angle positif) roue droite positif et gauche negatif
        if angle > 0: 
            self.vitesse_droite = self.VITESSE_TICKS
            self.vitesse_gauche = -self.VITESSE_TICKS
        else :
            self.vitesse_droite = - self.VITESSE_TICKS
            self.vitesse_gauche = self.VITESSE_TICKS
        
        print(f"On tourne de {angle} degre")
        self.etat = "TOURNE"

        self.debut_mvt(-nb_ticks, nb_ticks)


    #Fin action
    def standby(self):
        self.c.set_motor_speed(0,0)
        self.c.set_motor_shutdown_timeout(0.1)
        self.etat = "NEUTRE"
        self.ticks_gauche = 0
        self.ticks_droite = 0
        self.ticks_parcourus_gauche = 0
        self.ticks_parcourus_droite = 0
    
    def get_position(self):
        return (self.x, self.y, self.angle)
    
    def is_busy(self):
        return not(self.etat == "NEUTRE")
    
    def update(self):
        (nv_g,nv_d) = self.update_deplacement()

        #Si on ne bouge pas on ne fait rien tout  adeja ete mis a jour
        if self.etat == "NEUTRE":
            return

        ticks_parcourus_moyen = (abs(self.ticks_parcourus_gauche) + abs(self.ticks_parcourus_droite)) / 2.0
        ticks_moyen = (abs(self.ticks_gauche) + abs(self.ticks_droite)) / 2.0
        ticks_restants = ticks_moyen - ticks_parcourus_moyen
        
        # Si erreur_sync > 0 la gauche est en avance
        erreur_sync = abs(self.ticks_parcourus_gauche) - abs(self.ticks_parcourus_droite)

        # Kp = Force de la correction. 
        # Si ton robot oscille gauche/droite, baisse à 0.2
        # S'il ne se corrige pas assez vite, monte à 0.8
        Kp = 0.5 
        #correction = int(erreur_sync * Kp)

        VITESSE_MIN = 15 # augmente si n'atteint pas cible

        SEUIL_FREINAGE = 2500 # augmente si depasse cible

        vitesse_base = self.VITESSE_TICKS

        if ticks_restants < SEUIL_FREINAGE:
            # On ralentit progressivement
            ratio = ticks_restants / SEUIL_FREINAGE
            vitesse_base = int(VITESSE_MIN + (self.VITESSE_TICKS - VITESSE_MIN) * ratio)
            
        print("vitesse base",vitesse_base)

       # val_g = vitesse_base - correction
       # val_d = vitesse_base + correction
        
       # print("val g",val_g)
        #print("val d",val_d)

        
        # On s'assure que la vitesse ne tombe pas sous 0 à cause d'une trop grosse correction
        #val_g = max(0, val_g)
        #val_d = max(0, val_d)

        #on garde le signe
        self.vitesse_gauche = int(copysign(vitesse_base, self.ticks_gauche))
        self.vitesse_droite = int(copysign(vitesse_base, self.ticks_droite))

        print("vitesse droite",self.vitesse_droite)
        print("vitesse gauche",self.vitesse_gauche)
        #self.vitesse_gauche = int(copysign(self.VITESSE_TICKS, self.ticks_gauche))
        #self.vitesse_droite = int(copysign(self.VITESSE_TICKS, self.ticks_droite))


        self.c.set_motor_speed(self.vitesse_gauche, self.vitesse_droite)


        if ticks_parcourus_moyen >= ticks_moyen:
            print(f"Action '{self.etat}' terminée.")
            print(f"ticks voulu g : {self.ticks_gauche}, d : {self.ticks_droite}")
            print(f"ticks reels g : {self.ticks_parcourus_gauche}, d : {self.ticks_parcourus_droite}")
            self.standby()
            self.VITESSE_TICKS = 40
    

    # Fonction qui debute un mouvement
    def debut_mvt(self, nb_ticks_gauche, nb_ticks_droite) :

        self.c.get_relative_encoder_ticks(self.rel)#on reinitialise le nb de ticks relatif

        self.ticks_droite = nb_ticks_droite
        self.ticks_gauche = nb_ticks_gauche

        self.ticks_parcourus_droite = 0
        self.ticks_parcourus_gauche = 0

        self.c.set_motor_speed(self.vitesse_gauche, self.vitesse_droite)
    
    def update_deplacement(self):
        try :
            (nv_g, nv_d) = self.c.get_relative_encoder_ticks(self.rel)
            self.ticks_parcourus_gauche += nv_g
            self.ticks_parcourus_droite += nv_d

            dist_g = nv_g/self.NB_TICKS_PAR_CM
            dist_d = nv_d/self.NB_TICKS_PAR_CM
            
            dist_moyenne = (dist_d + dist_g)/2.0

            delta_angle_rad = (dist_d - dist_g) / self.DISTANCE_ENTRE_ROUES

            self.x += dist_moyenne * cos(radians(self.angle))
            self.y += dist_moyenne * sin(radians(self.angle))
            self.angle += degrees(delta_angle_rad)
            
            return (nv_g, nv_d)
        
        except Exception as e :
            print (f"Erreur encodeur : {e}")
            return (0,0)
    



