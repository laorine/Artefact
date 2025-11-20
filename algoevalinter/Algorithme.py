from Scrypte.API import arreter_course, capture, demarrer_course, drapeaux_a_capturer, maj_position
from time import sleep
from Scrypte.Camera import detecte
import math

#Mouvements moteurs

from Scrypte.mouvements import DeplacementsLocal

robot = DeplacementsLocal()

###----Mouvements------###

x_robot = 0.0   # cm
y_robot = 0.0   # cm
theta_robot = 0.0  # degrés

def maj_odom_avance(d_cm: float):
    """Met à jour (x, y) après un déplacement en ligne droite de d_cm cm."""
    global x_robot, y_robot, theta_robot
    theta_rad = math.radians(theta_robot)
    x_robot += d_cm * math.cos(theta_rad)
    y_robot += d_cm * math.sin(theta_rad)


def maj_odom_tourne(angle_deg: float):
    """Met à jour l'orientation après une rotation (en degrés)."""
    global theta_robot
    theta_robot = (theta_robot + angle_deg) % 360.0


def envoyer_position():
    """Envoie la position estimée au serveur."""
    # Conversion en entiers comme demandé par l’API (cm et degrés)
    maj_position(int(x_robot), int(y_robot), int(theta_robot))

###-----Mouvements-----###

def avance(d):
    robot.avance(d)
    maj_odom_avance(d)
    envoyer_position()

def tourne(a):
    robot.tourne(a)
    maj_odom_tourne(a)
    envoyer_position()

# CONSTANTES

d_visibilité = 30      #cm à compléter = Distance à avancer pour voir avec certitude un drapeau (face ou côté)
d_central = 50         #cm à compléter = Distance à la balise 1 ou 3 pour déterminer avec certitude s'il y a un drapeau aux secteurs extrêmes
d2 = 30                #cm à compléter = Distance à la balise 2 pour être sûr qu'il y a ou non un drapeau dans le secteur juxtaposé
d_proche = 40          #cm à compléter = Distance à avancer vers le milieu du secteur suivant pour être sûr qu'il y a ou non un drapeau
d_capture = 25         #cm = distance de capture (~20 cm)
d3 = 30
theta = 30             #° ouverture angulaire
omega = 4              #° on est bien aligné



# Mémoire locale des drapeaux détectés
DRAPEAUX_VUS = {}
Nb_drapeaux = 0
secteur_actuel = None
position_initiale = None

#Fonctions auxiliaires

def retour_camera():
    (ID, ANGLE1, ANGLE2, DIST)=detecte()
    return (ID, ANGLE1, DIST)

def is_fin_course():
    if Nb_drapeaux == 3:
        arreter_course()
        return 1
    return 0


def get_index(value, ID):
    try:
        return ID.index(value)
    except ValueError:
        return None


def memoriser_drapeaux():
    (ID, ANGLE1, DIST)=retour_camera()
    for val in ID:
        if val >= 4:
            DRAPEAUX_VUS[val] = {
    "secteur": secteur_actuel
}   
# Code

def approche_drapeau(num, dist_cible):
    (ID, ANGLE1, DIST)=retour_camera()
    idefix = get_index(num, ID)
    if idefix is None:
        return
    tourne(ANGLE1[idefix])
    sleep(0.6)
    (ID, ANGLE1, DIST)=retour_camera()
    while DIST[idefix] > dist_cible:
        avance(20)
        sleep(0.6)
        (ID, ANGLE1, DIST)=retour_camera()
        idefix = get_index(num, ID)
        if idefix is None:
            return
        tourne(ANGLE1[idefix])
        (ID, ANGLE1, DIST)=retour_camera()
        sleep(0.6)


def oriente_drapeau(num):
    (ID, ANGLE1, DIST)=retour_camera()    
    while num not in ID:
        tourne(theta)
        sleep(0.6)
        (ID, ANGLE1, DIST)=retour_camera()    

    return



def cherche_drapeau_dans_secteur(id_cible, secteur):

    steps = int(360 / theta)

    for rotation in range(steps):

        (ID, ANGLE1, DIST)=retour_camera()
    
        for val in ID:
            if val == id_cible:
             return val

    
            if val >= 4 and val != id_cible and val not in DRAPEAUX_VUS:
                DRAPEAUX_VUS[val] = {
                    "secteur": secteur
                     }

        tourne(theta)
        sleep(0.6)

    return None



def capturer_drapeau_complet(id, inner):

    global Nb_drapeaux

    (ID, ANGLE1, DIST)=retour_camera()
    idx = get_index(id, ID)
    if idx is None:
        return
            
    tourne(ANGLE1[idx])
    sleep(0.6)

    approche_drapeau(id, d_capture)

    memoriser_drapeaux()
    
    capture(id, secteur_actuel, inner)
    Nb_drapeaux += 1
    tourne(360)


def capturer_drapeau_central():

    global position_initiale, secteur_actuel

    marker = drapeaux_a_capturer()
    if not marker:
        print("Aucun drapeau à capturer (liste vide).")
        return False
    
    id_central = marker[0]


    (ID, ANGLE1, DIST)=retour_camera()

    while not ID:  #Tant que tu ne vois pas de drapeau
        avance(d_visibilité)
        (ID, ANGLE1, DIST)=retour_camera()
    
    if 0 in ID:

        (ID, ANGLE1, DIST)=retour_camera()
        index = get_index(0, ID)
        angle = ANGLE1[index]

        if angle > 0 :
            position_initiale = "C"
            secteur_actuel = "C"
            
            oriente_drapeau(3)
            approche_drapeau(3, d_central)
            secteur_actuel = "D"


        else :
             position_initiale = "B"
             secteur_actuel = "B"

             oriente_drapeau(1)
             approche_drapeau(1, d_central)
             secteur_actuel = "A"
        
    
        cherche_drapeau_dans_secteur(id_central, secteur_actuel)

        while(marker and id_central in marker):
            capturer_drapeau_complet(id_central, 1)
            sleep(1)
            marker = drapeaux_a_capturer()




    else :

        g = 0

        balise1_vue = False
        balise3_vue = False
        distance_b1 = None
        distance_b3 = None


        pas = int(360 / theta)
        for rotation in range(pas):
            (ID, ANGLE1, DIST)=retour_camera()
            if not balise1_vue and 1 in ID:
                balise1_vue = True
                (ID, ANGLE1, DIST)=retour_camera()
                index = get_index(1, ID)
                distance_b1 = DIST[index]
            if not balise3_vue and 3 in ID:
                balise3_vue = True
                (ID, ANGLE1, DIST)=retour_camera()
                index = get_index(3, ID)
                distance_b3 = DIST[index]
            if balise1_vue and balise3_vue:
                break
            tourne(theta)
    
        if balise1_vue and not balise3_vue:
            position_initiale = "B"
            secteur_actuel = "B"

        if balise3_vue and not balise1_vue:
            position_initiale = "C"
            secteur_actuel = "C"
        if balise1_vue and balise3_vue:
            if distance_b1 < distance_b3:
                 position_initiale = "B"
                 secteur_actuel = "B"
            else:
                position_initiale = "C"
                secteur_actuel = "C"
                g = 1

        while(marker and id_central in marker):
            capturer_drapeau_complet(id_central, 1)
            sleep(1)
            marker = drapeaux_a_capturer()

        if g == 1 :
            va_dans_secteur("A")

        else :
            va_dans_secteur("D")

    return True

def va_dans_secteur(secteur_cible):
   
    global secteur_actuel

    # Déjà au bon endroit ?
    if secteur_actuel == secteur_cible:
        return
    
    if secteur_actuel == "B" and secteur_cible == "C":
        oriente_drapeau(3)
        approche_drapeau(3, d_proche)
        oriente_drapeau(2)
        approche_drapeau(2, d_proche)

        secteur_actuel = "C"
        return

    if secteur_actuel == "C" and secteur_cible == "B":
        oriente_drapeau(1)
        approche_drapeau(1, d_proche)
        oriente_drapeau(2)
        approche_drapeau(2, d_proche)
        secteur_actuel = "B"
        return


    if secteur_actuel == "B" and secteur_cible == "A":
        oriente_drapeau(1)
        approche_drapeau(1, d3)
        secteur_actuel = "A"
        return

    if secteur_actuel == "A" and secteur_cible == "B":
        oriente_drapeau(2)
        approche_drapeau(2, d2)
        secteur_actuel = "B"
        return

    if secteur_actuel == "C" and secteur_cible == "D":
        oriente_drapeau(3)
        approche_drapeau(3, d2)
        secteur_actuel = "D"
        return

    if secteur_actuel == "D" and secteur_cible == "C":
        oriente_drapeau(2)
        approche_drapeau(2, d2)
        secteur_actuel = "C"
        return
    

def sens_horaire():
    va_dans_secteur("B")
    marker = drapeaux_a_capturer()
    if not marker:
        return None
    id_cible = marker[0]

    val = cherche_drapeau_dans_secteur(id_cible, secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, 0)
        sleep(1)
        marker = drapeaux_a_capturer()
        if not marker:
            return None
    
    va_dans_secteur("C")
    id_cible = marker[0]

    val = cherche_drapeau_dans_secteur(id_cible, secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, 0)
        sleep(1)

    if is_fin_course() :
        return 1
        
    marker = drapeaux_a_capturer()
    if not marker:
        return None


    va_dans_secteur("D")
    id_cible = marker[0]

    val = cherche_drapeau_dans_secteur(id_cible, secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, 0)
        sleep(1)

    if is_fin_course() :
        return  1 
    
    return None
    

def sens_trigo():
    va_dans_secteur("C")
    marker = drapeaux_a_capturer()
    if not marker:
        return None
    id_cible = marker[0]

    val = cherche_drapeau_dans_secteur(id_cible, secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, 0)
        sleep(1)
        marker = drapeaux_a_capturer()
        if not marker:
            return None

    va_dans_secteur("B")
    id_cible = marker[0]

    val = cherche_drapeau_dans_secteur(id_cible, secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, 0)
        sleep(1)

    if is_fin_course() :
        return 1
    
    marker = drapeaux_a_capturer()
    if not marker:
        return None

    va_dans_secteur("A")
    id_cible = marker[0]

    val = cherche_drapeau_dans_secteur(id_cible, secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, 0)
        sleep(1)

    if is_fin_course() :
        return 1
    
    return None
        
    

# Coordonnées de départ en fonction de la pastille (à remplir)
X_DEPART_HAUT = + +1,93
Y_DEPART_HAUT = +34
THETA_DEPART_HAUT = +3,14/16.0  # en degrés

X_DEPART_BAS = +1,93
Y_DEPART_BAS = -34
THETA_DEPART_BAS = -3,14/16

def initialiser_position_depart(mode: str):
    
    global x_robot, y_robot, theta_robot

    if mode == "haut":
        x_robot = X_DEPART_HAUT
        y_robot = Y_DEPART_HAUT
        theta_robot = THETA_DEPART_HAUT
    elif mode == "bas":
        x_robot = X_DEPART_BAS
        y_robot = Y_DEPART_BAS
        theta_robot = THETA_DEPART_BAS


def initialiser_position():
    
    global position_initiale

    dist1_min = None
    dist3_min = None

    steps = int(360 / theta)  # un tour complet en pas de 'theta'

    for _ in range(steps):
        sleep(0.6)
        (ID, ANGLE1, DIST) = retour_camera()

        for i, val in enumerate(ID):
            if val == 1:
                if dist1_min is None or DIST[i] < dist1_min:
                    dist1_min = DIST[i]
            elif val == 3:
                if dist3_min is None or DIST[i] < dist3_min:
                    dist3_min = DIST[i]

        tourne(theta)
        sleep(0.5)

    if dist1_min is None or dist3_min is None:
        print("Impossible de déterminer la position initiale (balise 1 ou 3 non vue).")
        return None

    if dist1_min < dist3_min:
        position_initiale = "haut"
        print("Position initiale estimée : HAUT")
        initialiser_position_depart("haut")
    else:
        position_initiale = "bas"
        print("Position initiale estimée : BAS")
        initialiser_position_depart("bas")

    return position_initiale



def automatisation():

    initialiser_position()

    demarrer_course()

    while (True):
        valeur = capturer_drapeau_central()
        if valeur == True:
            break

    marker = drapeaux_a_capturer()

    if secteur_actuel == "A":
        val = sens_horaire()
        if val == 1:
            return
        else :
            sens_trigo()
            return
        

    else :
        val = sens_trigo()
        if val == 1:
            return
        else :
            sens_horaire()
            return
        


if __name__ == "__main__":
    automatisation()