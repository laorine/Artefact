from API import *
from maj_etat import *
from Recherche import *


def robot_main():
    # I - Démarrer la course
    while True :
        reponse = debut_course()     #à coder : renvoie un booléen True si on a appuyé sur le site web pour démarrer la course
        if reponse :
            demarrer_course()
            break

    while True:
        # II - Vérifier l'état de la course
        etat = etat_course()
        if not etat:
            print("Erreur de connexion")
            break
        if  etat["status"] == 0:
            print("Course terminée")
            break

        # III - Envoyer les données au serveur sur l'état de la course
        mise_a_jour_etat()              #à coder : voir autre fichier dossier API

        # IV - Trouver un drapeau
        drapeau = recherche_drapeau()  # à finir de coder : on ne passe à la ligne suivante que s'il y a un drapeau à capturer
        if drapeau is None:
            break

        # V - est-on loin de la capture ?  on se dirige vers le drapeau pour le faire couler
        while True :
            aller_vers(drapeau)      #à coder : dit au moteur va vers ce drapeau et comment (tourne, avance, etc.)
            mise_a_jour_etat()

            dist = distance(drapeau)     #à coder pour la caméra : quelle est la distance au drapeau ?
            if dist < 5 : #on est à moins de 5cm ! On attaque !
                capture(drapeau)
                break #soit le drapeau est capturé soit il y a un problème, on change de drapeau
        

    # VI - Arrêter la course
    arreter_course()


robot_main()
