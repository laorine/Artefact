from API import drapeaux_a_capturer, arreter_course
from maj_etat import *
import time

def recherche_drapeau():
    """
    Balaye à 360° pour chercher un drapeau.
    Si aucun drapeau trouvé, avance un peu et recommence.
    Renvoie : le drapeau trouvé (sinon None pour fin d'épreuve)
    """
    
    print("Début de la recherche de drapeaux")
    
    nb_tours = 0  # Compte le nombre de rotations effectués
    
    while True:
        # I - État de la course
        time.sleep(1)
        etat = etat_course()
        if not etat or etat["status"] != 0:
            return None
        
        # II - On cherche des drapeaux à capturer : on effectue un balayage complet à 360° (36 pas de 10°)
        for i in range(36):

            mise_a_jour_etat()
            drapeau = drapeau_en_vue()  # à coder (La caméra détecte-t-elle un drapeau : renvoie un booléen)

            if drapeau:  # un drapeau en vue mousaillon
                print(f"Drapeau repéré après {i*10}° de rotation !")
                
                marker = drapeaux_a_capturer()    #Y'a t'il des drapeaux à capturer ?
                if drapeau in marker:   #le drapeau visualisé est à capturer !
                    #à coder pour moi : le drapeau est-il dans le cercle, si oui :
                    return drapeau
                else :
                    print("Déja capturé")

            tourne(10)  # à coder (rotation moteur) : on fait tourner le robot de 10 degré sur lui même
        
        # II - Aucun drapeau trouvé après un tour complet : On se déplace légèrement pour changer de point de vue dans le cercle
        print("On avance de 10 cm pour changer de position")
        avance(10)  # à coder (avancer en ligne droite dans le cercle)
        mise_a_jour_etat()