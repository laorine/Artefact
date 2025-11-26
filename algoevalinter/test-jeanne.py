

import time
from mouvements import *
from camera_class import *


robot=DeplacementsLocal()
cam=Camera()
def strategie_balise_centre():
    print("Début de la stratégie : avancer de 20 cm")
    robot.avance(100)
    time.sleep(0.5)

    # --- Balayage de recherche ---
    for i in range(4):

        ids, angle1, angle2, distances = cam.detecte() # attention diffrencier balise / repères

        if len(ids)>0 :   # si au moins une balise détectée
            print("Balise détectée :", ids)

            # on sélectionne la balise la plus proche
            idx_min = distances.index(min(distances))
            id_cible = ids[idx_min]
            if id_cible > 3 or id_cible==0 :
                dist_cible = distances[idx_min]
                angle1_cible=angle1[idx_min]
                print(f"Balise {id_cible} trouvée à {dist_cible:.2f} cm")
                
                while dist_cible>30:
                    print("dist2 = ", dist_cible)
                    ids, angle1, angle2, distances = cam.detecte()

                    if len(ids) == 0 or id_cible not in ids :
                        print("Perte de la balise ! On arrête l'approche.")
                        robot.avance(-10)
                        time.sleep(2)
                        robot.tourne(8)
                        dist_cible = distances[idx] + 10
                        break


                    # on récupère les nouvelles valeurs
                    if isinstance(ids, list):
                        ids_list = ids
                    else:
                        ids_list = ids.flatten().tolist()
                    print(ids_list)
                    idx = ids_list.index(id_cible)
                    #idx = ids.index(id_cible)
                    angle1_cible = angle1[idx]
                    print("dist = ", dist_cible)
                    print("angle = ", angle1_cible)
                    if abs(angle1_cible)<10:
                        robot.avance(8)
                        time.sleep(2)
                    else :
                        if angle1_cible > 0:    #attention pas super sure
                            robot.tourne(-10) 
                            time.sleep(2) #droite
                        else :
                            robot.tourne(10)
                            time.sleep(2)
                    ids, angle1, angle2, distances = cam.detecte()
                    idx = ids_list.index(id_cible)
                    dist_cible = distances[idx]
                print("Objectif atteint : distance 20 cm")
                time.sleep(1)
                robot.tourne(360)
                return True

        else :
            print("Aucune balise trouvée → rotation de 10°")
            robot.tourne(-8)
            time.sleep(2)
        # aucune balise vue → on tourne un peu


    robot.tourne(50)
    time.sleep(2)

    # --- Balayage de recherche ---
    for i in range(3):

        ids, angle1, angle2, distances = cam.detecte() # attention diffrencier balise / repères

        if len(ids)>0 :   # si au moins une balise détectée
            print("Balise détectée :", ids)

            # on sélectionne la balise la plus proche
            idx_min = distances.index(min(distances))
            id_cible = ids[idx_min]
            if id_cible > 3 or id_cible==0:
                dist_cible = distances[idx_min]
                angle1_cible=angle1[idx_min]
                print(f"Balise {id_cible} trouvée à {dist_cible:.2f} cm")
                
                while dist_cible>30:
                    ids, angle1, angle2, distances = cam.detecte()

                    if len(ids) == 0 or id_cible not in ids :
                        print("Perte de la balise ! On arrête l'approche.")
                        robot.avance(-10)
                        time.sleep(2)
                        robot.tourne(-8)
                        time.sleep(2)

                    # on récupère les nouvelles valeurs
                    if isinstance(ids, list):
                        ids_list = ids
                    else:
                        ids_list = ids.flatten().tolist()
                    idx = ids_list.index(id_cible)
                    dist_cible = distances[idx]
                    angle1_cible = angle1[idx]
                    print("dist = ", dist_cible)
                    print("angle = ", angle1_cible)
                    if abs(angle1_cible)<15:
                        robot.avance(8)
                        time.sleep(2)
                    else :
                        if angle1_cible > 0:    #attention pas super sure
                            robot.tourne(-8)
                            time.sleep(2)  #droite
                        else :
                            robot.tourne(8)
                            time.sleep(2)
                print("Objectif atteint : distance 20 cm")
                time.sleep(1)
                robot.tourne(360)
                time.sleep(2)
                return True

        else :
            print("Aucune balise trouvée → rotation de 10°")
            robot.tourne(8)
            time.sleep(2)
        # aucune balise vue → on tourne un peu


    print("Aucune balise trouvée après balayage.")
    return strategie_recherche_balises()



def approche_balise(id_cible,dist_cible):
    """
    Approche progressive jusqu'à ce que la balise id_cible soit à 20 cm.
    """

    while dist_cible>30:
        ids, angle1, angle2, distances = cam.detecte()
    
        if len(ids) == 0 or id_cible not in ids :
            print("Perte de la balise ! On arrête l'approche.")
            robot.avance(-10)
            time.sleep(2)
            robot.tourne(8)
            time.sleep(2)
    
    
        # on récupère les nouvelles valeurs
        if isinstance(ids, list):
            ids_list = ids
        else:
            ids_list = ids.flatten().tolist()
        idx = ids_list.index(id_cible)
        dist_cible = distances[idx]
        angle1_cible = angle1[idx]
        print("dist = ", dist_cible)
        print("angle = ", angle1_cible)
        if abs(angle1_cible)<10:
            robot.avance(8)
            time.sleep(2)
        else :
            if angle1_cible > 0:    #attention pas super sure
                robot.tourne(-8) 
                time.sleep(2) #droite
            else :
                robot.tourne(8)
                time.sleep(2)
    print("Objectif atteint : distance 20 cm")
    time.sleep(1)
    robot.tourne(360)
    time.sleep(2)
    return True

def scan_360():
    """
    Réalise un balayage complet de 360° par pas de 10°.
    Retourne True si une balise a été trouvée et traitée, sinon False.
    """
    print("Début du balayage 360°...")

    for step in range(12):
        robot.tourne(30)
        time.sleep(2)

        ids, angle1, angle2, distances = cam.detecte()

        if len(ids) == 0:
            continue

        # Sélection de la balise la plus proche
        idx_min = distances.index(min(distances))
        id_cible = ids[idx_min]

        # Balises internes = ID > 3
        if id_cible > 3:
            print(f"Balise {id_cible} détectée pendant le 360°")
            return approche_balise(id_cible)

    print("Aucune balise détectée pendant le 360°.")
    return False


def strategie_recherche_balises():
    """
    Stratégie globale :
    - Faire un 360° par pas de 10°
    - Si aucune balise trouvée → se décaler (45° + 15 cm) et recommencer
    """
    while True:
        trouve = scan_360()

        if trouve:
            print("Objectif effectué.")
            return True

        print("Aucune balise détectée : repositionnement du robot...")
        robot.tourne(-45)  # rotation vers la droite
        time.sleep(2)
        robot.avance(30)
        time.sleep(2)

if __name__ == "__main__":
    strategie_balise_centre()