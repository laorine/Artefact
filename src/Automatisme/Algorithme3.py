from API import arreter_course, capture, demarrer_course, drapeaux_a_capturer
from time import sleep


# CONSTANTES

d_visibilité = 10      #cm à compléter = Distance à avancer pour voir avec certitude un drapeau (face ou côté)
d_central = 15         #cm à compléter = Distance à la balise 1 ou 3 pour déterminer avec certitude s'il y a un drapeau aux secteurs extrêmes
d2 = 20                #cm à compléter = Distance à la balise 2 pour être sûr qu'il y a ou non un drapeau dans le secteur juxtaposé
d_proche = 20          #cm à compléter = Distance à avancer vers le milieu du secteur suivant pour être sûr qu'il y a ou non un drapeau
d_capture = 25         #cm = distance de capture (~20 cm)
d3 = 20
theta = 30             #° ouverture angulaire
omega = 4              #° on est bien aligné



# Mémoire locale des drapeaux détectés
DRAPEAUX_VUS = {}
Nb_drapeaux = 0

#Fonctions auxiliaires

def is_fin_course():
    if Nb_drapeaux == 3:
        arreter_course()
        return 1


def get_index(value):
    try:
        ID = view.get_id_list()
        return ID.index(value)
    except ValueError:
        return None


def memoriser_drapeaux():
    """Enregistre tous les drapeaux numérotés déjà vus."""
    ID = view.get_id_list()
    for i, val in enumerate(ID):
        if val >= 4:
            DRAPEAUX_VUS[val] = {
    "secteur": view.get_secteur_actuel
}   
# Code

def approche_drapeau(num, dist_cible):
    idefix = get_index(num)
    if idefix is None:
        return
    angle = view.get_ANGLE1_list()
    add.event("TURN", angle[idefix])
    sleep(0.1)
    DIST = view.get_DIST_list()
    while DIST[idefix] > dist_cible:
        add_event("AVANCE", 20)
        sleep(0.1)
        idefix = get_index(num)
        if idefix is None:
            return
        ANGLE1 = view.get_ANGLE1_list()
        add.event("TURN", ANGLE1[idefix])
        sleep(0.1)


def oriente_drapeau(num):
    ID = view.get_id_list()
    while num not in ID:
        add.event("TURN", theta)
        sleep(0.1)
        ID = view.get_id_list()



def cherche_drapeau_dans_secteur(id_cible, secteur):

    """
    Balaye un secteur complet en tournant sur place.
    - Si le drapeau à récupérer apparaît → on le renvoie immédiatement
    - Si un autre drapeau extérieur apparaît → on le mémorise
    - Si rien trouvé → renvoie None
    """

    # 1 tour complet = 360° / theta pas
    steps = int(360 / theta)

    for rotation in range(steps):

        ID = view.get_id_list()

        # Lire toutes les détections
        for val in ID:

            # C'est le drapeau demandé
            if val == id_cible:
                return val

            # Sinon c'est un drapeau non capturé
            if val >= 4 and val != id_cible and val not in DRAPEAUX_VUS:
                    DRAPEAUX_VUS[val] = {
                        "secteur": secteur
                    }

        add.event("TURN", theta)
        sleep(0.1)

    return None



def capturer_drapeau_complet(id, inner):

    global Nb_drapeaux

    idx = get_index(id)
    if idx is None:
        return
            
    ANGLE1 = view.get_ANGLE1_list()

    add.event("TURN", ANGLE1[idx])
    sleep(0.1)

    DIST = view.get_DIST_list()

    while DIST[idx] > d_capture:
        add.event("AVANCE", 20)
        sleep(0.1)
        idx = get_index(id)
        if idx is None:
            return
        add.event("TURN", ANGLE1[idx])
        sleep(0.1)

    memoriser_drapeaux()
    info = DRAPEAUX_VUS[id]
    
    capture(id, view.secteur_actuel , inner)
    Nb_drapeaux += 1
    add.event("TURN", 360)


def capturer_drapeau_central():

    id_drapeau_central = 0

    ID = view.get_id_list()


    while not ID:  #Tant que tu ne vois pas de drapeau
        add.event("AVANCE", d_visibilité)
        ID = view.get_id_list()

    if 0 in ID:

        index = get_index(0)
        ANGLE1 = view.get_ANGLE1_list()
        angle = ANGLE1[index]

        if angle > 0 :
            view.set_position_initiale = "C"
            view.set_secteur_actuel = "C"
            
            oriente_drapeau(3)
            approche_drapeau(3, d_central)
            view.set_secteur_actuel = "D"
            add.event("TURN", -theta)
            sleep(0.1)


        else :
             view.set_position_initiale = "B"
             view.set_secteur_actuel = "B"

             oriente_drapeau(1)
             approche_drapeau(1, d_central)
             view.set_secteur_actuel = "A"
             add.event("TURN", +theta)
             sleep(0.1)

        while not any(id >= 4 for id in ID):
                add.event("TURN", -theta)
                sleep(0.1)
        
        id_drapeau_central = max(ID)

        DRAPEAUX_VUS[id_drapeau_central] = {"secteur" : view.position_initiale}
            
        capturer_drapeau_complet(id_drapeau_central, 1)


    else :

        g = 0

        balise1_vue = False
        balise3_vue = False
        distance_b1 = None
        distance_b3 = None

        id_drapeau_central = max(ID)
        
        pas = int(360 / theta)
        for rotation in range(pas):
            if not balise1_vue and 1 in ID:
                balise1_vue = True
                index = get_index(1)
                distance_b1 = DIST[index]
            if not balise3_vue and 3 in ID:
                balise3_vue = True
                index = get_index(3)
                distance_b3 = DIST[index]
            if balise1_vue and balise3_vue:
                break
            add.event("TURN", theta)
    
        if balise1_vue and not balise3_vue:
            view.set_position_initiale = "B"
            view.set_secteur_actuel = "B"

        if balise3_vue and not balise1_vue:
            view.set_position_initiale = "C"
            view.set_secteur_actuel = "C"
        if balise1_vue and balise3_vue:
            if distance_b1 < distance_b3:
                 view.set_position_initiale = "B"
                 view.set_secteur_actuel = "B"
            else:
                view.set_position_initiale = "C"
                view.set_secteur_actuel = "C"
                g = 1

        capturer_drapeau_complet(id_drapeau_central, 1)

        if g == 1 :
            va_dans_secteur("A")

        else :
            va_dans_secteur("D")


        return(id_drapeau_central)


def va_dans_secteur(secteur_cible):
    """
    On suppose que :
      - view.secteur_actuel contient le secteur actuel ("A","B","C","D")
      - le secteur cible est toujours voisin du secteur actuel.
    """

    secteur_actuel = view.get_secteur_actuel

    # Déjà au bon endroit ?
    if secteur_actuel == secteur_cible:
        return
    
    if secteur_actuel == "B" and secteur_cible == "C":
        oriente_drapeau(3)
        approche_drapeau(3, d_proche)
        oriente_drapeau(2)
        approche_drapeau(2, d_proche)

        view.set_secteur_actuel = "C"
        return

    if secteur_actuel == "C" and secteur_cible == "B":
        oriente_drapeau(1)
        approche_drapeau(1, d_proche)
        oriente_drapeau(2)
        approche_drapeau(2, d_proche)
        view.set_secteur_actuel = "B"
        return


    if secteur_actuel == "B" and secteur_cible == "A":
        oriente_drapeau(1)
        approche_drapeau(1, d3)
        view.set_secteur_actuel = "A"
        return

    if secteur_actuel == "A" and secteur_cible == "B":
        oriente_drapeau(2)
        approche_drapeau(2, d2)
        view.set_secteur_actuel = "B"
        return

    if secteur_actuel == "C" and secteur_cible == "D":
        oriente_drapeau(3)
        approche_drapeau(3, d2)
        view.set_secteur_actuel = "D"
        return

    if secteur_actuel == "D" and secteur_cible == "C":
        oriente_drapeau(2)
        approche_drapeau(2, d2)
        view.set_secteur_actuel = "C"
        return
    

def sens_horaire():
    va_dans_secteur("B")
    id_cible = marker[0]["id"]
    inner = marker[0]["i"]

    val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, inner)

    marker = drapeaux_a_capturer()
    
    va_dans_secteur("C")
    id_cible = marker[0]["id"]
    inner = marker[0]["i"]

    val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, inner)

    if is_fin_course() :
        return 1
        
    marker = drapeaux_a_capturer()


    va_dans_secteur("D")
    id_cible = marker[0]["id"]
    inner = marker[0]["i"]

    val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, inner)

    if is_fin_course() :
        return  1 
    
    return None
    

def sens_trigo():
    va_dans_secteur("C")
    id_cible = marker[0]["id"]
    inner = marker[0]["i"]

    val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, inner)

    marker = drapeaux_a_capturer()

    va_dans_secteur("B")
    id_cible = marker[0]["id"]
    inner = marker[0]["i"]

    val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, inner)

    if is_fin_course() :
        return -1

    va_dans_secteur("A")
    id_cible = marker[0]["id"]
    inner = marker[0]["i"]

    val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel)
    if val == id_cible:
        capturer_drapeau_complet(id_cible, inner)

    if is_fin_course() :
        return -1
    
    return None
        
    
        


def automatisation():

    demarrer_course()
    capturer_drapeau_central()

    marker = drapeaux_a_capturer()

    if view.get_secteur_actuel == "A":
        val = sens_horaire()
        if val == 1:
            return
        else :
            sens_trigo()
            return
        

    else :
        val = sens_trigo()
        if val == 1:
            sens_horaire()
            return
        



    



