import time
from API import *

def robot_main():
    # I - Démarrer la course
    reponse = demarrage_course()
    

    while True:
        # II - Vérifier l'état de la course
        etat = etat_course()
        if not etat["status"] == 0:
            print("Course terminée")
            break

        # III - Récupérer la liste des drapeaux à capturer
        drapeaux = recup_drapeaux()
        if not drapeaux:
            print("Aucun drapeau à capturer pour l'instant")
            time.sleep(1)
            continue

        # IV - Traiter chaque drapeau


   
    # Arrêter la course
    arreter_course()
    print("TERMINÉ !!!")


robot_main()
