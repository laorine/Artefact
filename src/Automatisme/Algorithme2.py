from API import arreter_course, capture, demarrer_course, drapeaux_a_capturer
from time import sleep

# On suppose qu'existent ailleurs :
# - un objet global `view`
# - une fonction `add_event(action, valeur)`


# CONSTANTES

d_visibilité = 10      # cm = distance à avancer pour voir avec certitude un drapeau (face ou côté)
d_central = 15         # cm = distance à la balise 1 ou 3 pour bien se placer pour le drapeau central
d2 = 20                # cm = distance à la balise 2 pour tester un secteur juxtaposé
d_proche = 20          # cm = distance pour aller vers le milieu d'un secteur
d_capture = 25         # cm = distance de capture (~20 cm)
d3 = 20                # cm = distance pour passer d'un secteur à un autre via balise 1 ou 3
theta = 30             # ° ouverture angulaire de scan
omega = 4              # ° tolérance / alignement (pas utilisée ici mais gardée)

# Mémoire locale des drapeaux détectés
DRAPEAUX_VUS = {}
Nb_drapeaux = 0


# ========================
#    FONCTIONS AUXILIAIRES
# ========================

def is_fin_course():
    """Arrête la course si on a capturé 3 drapeaux. Renvoie True si course finie."""
    global Nb_drapeaux
    if Nb_drapeaux >= 3:
        arreter_course()
        return True
    return False


def get_index(value):
    """Retourne l'indice de 'value' dans la liste des IDs de view, ou None si absent."""
    try:
        ID = view.get_id_list()
        return ID.index(value)
    except (ValueError, AttributeError):
        return None


def memoriser_drapeaux():
    """Enregistre tous les drapeaux numérotés déjà vus dans DRAPEAUX_VUS."""
    ID = view.get_id_list()
    secteur = view.get_secteur_actuel()
    for i, val in enumerate(ID):
        if val >= 4:
            DRAPEAUX_VUS[val] = {
                "secteur": secteur
            }


def approche_drapeau(num, dist_cible):
    """
    Approche le drapeau 'num' jusqu'à une distance <= dist_cible.
    Utilise les listes ANGLE1 et DIST de view et génère des événements moteurs.
    """

    while True:
        idx = get_index(num)
        if idx is None:
            return

        ANGLE1 = view.get_ANGLE1_list()
        DIST = view.get_DIST_list()

        # On s'aligne sur le drapeau
        add_event("TURN", ANGLE1[idx])
        sleep(0.1)

        # Mise à jour distance
        DIST = view.get_DIST_list()
        if DIST[idx] <= dist_cible:
            break

        # On avance un peu
        add_event("AVANCE", 20)
        sleep(0.1)


def oriente_drapeau(num):
    """Tourne jusqu'à voir le drapeau 'num' dans la liste ID."""
    while True:
        ID = view.get_id_list()
        if num in ID:
            return
        add_event("TURN", theta)
        sleep(0.1)


def cherche_drapeau_dans_secteur(id_cible, secteur):
    """
    Balaye un secteur complet en tournant sur place.
    - Si le drapeau à récupérer (id_cible) apparaît → on le renvoie immédiatement
    - Si un autre drapeau numéroté apparaît → on le mémorise dans DRAPEAUX_VUS
    - Si rien trouvé → renvoie None
    """

    steps = int(360 / theta)

    for _ in range(steps):

        ID = view.get_id_list()

        for val in ID:
            # C'est le drapeau demandé
            if val == id_cible:
                return val

            # Sinon c'est un drapeau numéroté non encore mémorisé
            if val >= 4 and val != id_cible and val not in DRAPEAUX_VUS:
                DRAPEAUX_VUS[val] = {
                    "secteur": secteur
                }

        add_event("TURN", theta)
        sleep(0.1)

    return None


def capturer_drapeau_complet(id, inner):
    """
    Approche un drapeau donné, l'aligne, le capture via l'API,
    incrémente Nb_drapeaux et réalise un tour complet sur place.
    """

    global Nb_drapeaux

    while True:
        idx = get_index(id)
        if idx is None:
            return

        ANGLE1 = view.get_ANGLE1_list()
        DIST = view.get_DIST_list()

        # S'aligne
        add_event("TURN", ANGLE1[idx])
        sleep(0.1)

        DIST = view.get_DIST_list()
        if DIST[idx] <= d_capture:
            break

        add_event("AVANCE", 20)
        sleep(0.1)

    # Mémorisation et capture
    memoriser_drapeaux()
    secteur = view.get_secteur_actuel()

    capture(id, secteur, inner)
    Nb_drapeaux += 1

    # Tour complet
    add_event("TURN", 360)
    sleep(0.1)


# ==========================
#    CAPTURE DRAPEAU CENTRAL
# ==========================

def capturer_drapeau_central():
    """
    Va chercher le drapeau central :
    - avance jusqu'à voir quelque chose
    - si on voit 0 → utilise l'angle pour déterminer côté
    - sinon → utilise les balises 1 et 3 pour déduire B ou C
    - capture le drapeau central (inner = 1)
    - se place ensuite en secteur A ou D selon la configuration
    """

    id_drapeau_central = None

    # 1. Avancer jusqu'à voir quelque chose
    while True:
        ID = view.get_id_list()
        if ID:
            break
        add_event("AVANCE", d_visibilité)
        sleep(0.1)

    ID = view.get_id_list()

    # --- CAS 1 : on voit le marqueur 0 (une face du drapeau central) ---
    if 0 in ID:

        index = get_index(0)
        ANGLE1 = view.get_ANGLE1_list()
        angle = ANGLE1[index]

        # angle > 0 → côté "bas" : C/D
        if angle > 0:
            view.set_position_initiale("C")
            view.set_secteur_actuel("C")

            oriente_drapeau(3)
            approche_drapeau(3, d_central)

            view.set_secteur_actuel("D")
            add_event("TURN", -theta)
            sleep(0.1)

        # angle <= 0 → côté "haut" : B/A
        else:
            view.set_position_initiale("B")
            view.set_secteur_actuel("B")

            oriente_drapeau(1)
            approche_drapeau(1, d_central)

            view.set_secteur_actuel("A")
            add_event("TURN", theta)
            sleep(0.1)

        # On tourne jusqu'à voir un drapeau numéroté
        while True:
            ID = view.get_id_list()
            nums = [v for v in ID if v >= 4]
            if nums:
                id_drapeau_central = max(nums)
                break
            add_event("TURN", -theta)
            sleep(0.1)

        DRAPEAUX_VUS[id_drapeau_central] = {
            "secteur": view.get_position_initiale()
        }

        capturer_drapeau_complet(id_drapeau_central, 1)

    # --- CAS 2 : on ne voit pas 0, mais déjà un drapeau numéroté ---
    else:
        g = 0  # indicateur pour savoir si on est plutôt côté C

        balise1_vue = False
        balise3_vue = False
        distance_b1 = None
        distance_b3 = None
        id_drapeau_central = None

        pas = int(360 / theta)

        for _ in range(pas):
            ID = view.get_id_list()
            DIST = view.get_DIST_list()

            # Balise 1
            if not balise1_vue and 1 in ID:
                idx1 = ID.index(1)
                balise1_vue = True
                distance_b1 = DIST[idx1]

            # Balise 3
            if not balise3_vue and 3 in ID:
                idx3 = ID.index(3)
                balise3_vue = True
                distance_b3 = DIST[idx3]

            # Drapeau central supposé : le plus grand ID >= 4 vu
            nums = [v for v in ID if v >= 4]
            if nums:
                id_drapeau_central = max(nums)

            if balise1_vue and balise3_vue and id_drapeau_central is not None:
                break

            add_event("TURN", theta)
            sleep(0.1)

        # Détermination de la position initiale
        if balise1_vue and not balise3_vue:
            view.set_position_initiale("B")
            view.set_secteur_actuel("B")

        elif balise3_vue and not balise1_vue:
            view.set_position_initiale("C")
            view.set_secteur_actuel("C")

        elif balise1_vue and balise3_vue:
            if distance_b1 is not None and distance_b3 is not None and distance_b1 < distance_b3:
                view.set_position_initiale("B")
                view.set_secteur_actuel("B")
            else:
                view.set_position_initiale("C")
                view.set_secteur_actuel("C")
                g = 1

        # Capture du drapeau central (cercle intérieur)
        if id_drapeau_central is not None:
            capturer_drapeau_complet(id_drapeau_central, 1)

        # Puis placement vers A ou D
        if g == 1:
            va_dans_secteur("A")
        else:
            va_dans_secteur("D")

    return id_drapeau_central


# ==========================
#   DEPLACEMENT PAR SECTEUR
# ==========================

def va_dans_secteur(secteur_cible):
    """
    On suppose que :
      - view.get_secteur_actuel() renvoie le secteur actuel ("A","B","C","D")
      - le secteur cible est toujours voisin du secteur actuel.
    """

    secteur_actuel = view.get_secteur_actuel()

    if secteur_actuel == secteur_cible:
        return

    # B <-> C
    if secteur_actuel == "B" and secteur_cible == "C":
        oriente_drapeau(3)
        approche_drapeau(3, d_proche)
        oriente_drapeau(2)
        approche_drapeau(2, d_proche)
        view.set_secteur_actuel("C")
        return

    if secteur_actuel == "C" and secteur_cible == "B":
        oriente_drapeau(1)
        approche_drapeau(1, d_proche)
        oriente_drapeau(2)
        approche_drapeau(2, d_proche)
        view.set_secteur_actuel("B")
        return

    # B <-> A
    if secteur_actuel == "B" and secteur_cible == "A":
        oriente_drapeau(1)
        approche_drapeau(1, d3)
        view.set_secteur_actuel("A")
        return

    if secteur_actuel == "A" and secteur_cible == "B":
        oriente_drapeau(2)
        approche_drapeau(2, d2)
        view.set_secteur_actuel("B")
        return

    # C <-> D
    if secteur_actuel == "C" and secteur_cible == "D":
        oriente_drapeau(3)
        approche_drapeau(3, d2)
        view.set_secteur_actuel("D")
        return

    if secteur_actuel == "D" and secteur_cible == "C":
        oriente_drapeau(2)
        approche_drapeau(2, d2)
        view.set_secteur_actuel("C")
        return


# ==========================
#   STRATEGIES HORAIRE/TRIGO
# ==========================

def sens_horaire():
    """
    Parcours des secteurs dans le sens horaire : A -> B -> C -> D
    (On suppose qu'on part de A après le drapeau central.)
    Renvoie 1 si la course est terminée, None sinon.
    """

    # Secteur B
    va_dans_secteur("B")
    markers = drapeaux_a_capturer()
    if markers:
        id_cible = markers[0]     # /api/list renvoie une liste d'IDs
        inner = 0                 # drapeaux extérieurs dans l'épreuve intermédiaire
        val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel())
        if val == id_cible:
            capturer_drapeau_complet(id_cible, inner)
            if is_fin_course():
                return 1

    # Secteur C
    va_dans_secteur("C")
    markers = drapeaux_a_capturer()
    if markers:
        id_cible = markers[0]
        inner = 0
        val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel())
        if val == id_cible:
            capturer_drapeau_complet(id_cible, inner)
            if is_fin_course():
                return 1

    # Secteur D
    va_dans_secteur("D")
    markers = drapeaux_a_capturer()
    if markers:
        id_cible = markers[0]
        inner = 0
        val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel())
        if val == id_cible:
            capturer_drapeau_complet(id_cible, inner)
            if is_fin_course():
                return 1

    return None


def sens_trigo():
    """
    Parcours des secteurs dans le sens trigonométrique : D -> C -> B -> A
    (On suppose qu'on part de D après le drapeau central.)
    Renvoie 1 si la course est terminée, None sinon.
    """

    # Secteur C
    va_dans_secteur("C")
    markers = drapeaux_a_capturer()
    if markers:
        id_cible = markers[0]
        inner = 0
        val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel())
        if val == id_cible:
            capturer_drapeau_complet(id_cible, inner)
            if is_fin_course():
                return 1

    # Secteur B
    va_dans_secteur("B")
    markers = drapeaux_a_capturer()
    if markers:
        id_cible = markers[0]
        inner = 0
        val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel())
        if val == id_cible:
            capturer_drapeau_complet(id_cible, inner)
            if is_fin_course():
                return 1

    # Secteur A
    va_dans_secteur("A")
    markers = drapeaux_a_capturer()
    if markers:
        id_cible = markers[0]
        inner = 0
        val = cherche_drapeau_dans_secteur(id_cible, view.get_secteur_actuel())
        if val == id_cible:
            capturer_drapeau_complet(id_cible, inner)
            if is_fin_course():
                return 1

    return None


# ==========================
#        AUTOMATISATION
# ==========================

def automatisation():

    demarrer_course()

    # 1. Capture du drapeau central
    capturer_drapeau_central()

    # 2. Décision du sens de parcours selon le secteur où on se trouve
    secteur = view.get_secteur_actuel()

    if secteur == "A":
        # On essaie d'abord le sens horaire
        val = sens_horaire()
        if val == 1:
            return
        # sinon on tente l'autre sens si ce n'est pas fini
        sens_trigo()
    else:
        # On est côté "bas" (D), on essaie d'abord le sens trigonométrique
        val = sens_trigo()
        if val == 1:
            return
        sens_horaire()