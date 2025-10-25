#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import requests
#bibliothèque python pour gérer les requêtes HTML


# In[ ]:


#reponse.status_code	Le code HTTP retourné par le serveur (200, 400, 503…)
#reponse.text	Le contenu de la réponse sous forme de chaîne de caractères (string)
#reponse.json()	Si le serveur retourne du JSON, cette méthode convertit la réponse en dictionnaire Python
#reponse.content	Contenu brut de la réponse (bytes)
#reponse.headers	Les en-têtes HTTP de la réponse


# In[ ]:


URL = "http://proj103.r2.enst.fr"


# In[ ]:


def maj_position(XVAL, YVAL, ANGLE=0):
    #XVAL, YVAL : coordonnées en cm (entiers)
    #ANGLE : angle du robot en radians (optionnel : par défaut 0)

    """
    Met à jour les données de position du robot sur le serveur
    Renvoie la réponse HTTP pour contrôle d'erreur

    """
    
    reponse = requests.post(f"{URL}/api/pos?x={XVAL}&y={YVAL}&angle={ANGLE}")
    #envoie des position/angles au serveur
    
    if reponse.status_code != 200:
        print("Erreur dans l'envoie de position")
    return reponse
#renvoie un code qui indique si erreur ou non


# In[ ]:


def recup_drapeaux():

    """
    Réupère la liste des drapeaux à capturer sur le serveur
    Renvoie cette liste sous la forme d'une liste

    """

    reponse = requests.get(f"{URL}/api/list")
    #récupère les drapeaux à valider
    
    if reponse.status_code != 200:
        print(f"Erreur dans la récupération de drapeaux à capturer restant: {reponse}")
        return []
    
    DONNEES = reponse.json()
    #la commande crée un dictionnaire qui contient les éléments du fichier
    #ici la liste des drapeaux est stockée dans "markers"
    
    marker = DONNEES["markers"]
    #liste des drapeaux
    
    return marker


# In[ ]:


def capture(MID, MSEC, MINNER):
    #MID : identifiant du marqueur trouvé
    #MSEC : nom du secteur où se trouve le marqueur, dans [A, H]
    #MINNER : entier valant 1 si le marqueur se trouve sur le cercle intérieur, 0 sinon

    """
    Envoie les drapeux trouvés et leurs informations (identifiant, secteur, dans le cercle ?)
    Renvoie la réponse HTTP pour contrôle d'erreur

    """
    
    reponse = requests.post(f"{URL}/api/marker?id={MID}&sector={MSEC}&inner={MINNER}")
    #envoie des données au serveur
    
    if reponse.status_code != 200:
        print("Erreur dans l'envoie des données de capture")
    
    return reponse
#renvoie un code qui indique une erreur ou non


# In[ ]:


def etat_course():

    """
    Demande toutes les données connues sur l'état de la course au serveur
    Renvoie sous la forme d'un dictionnaire : 
    - status : course démarrée ? 1 si oui, 0 sinon
    - elapsed : temps écoulé depuis le début de l'épreuve
    - active_list : identifiant de l'index de liste de drapeaux en cours
    - positions : liste des positions pour chaque équipe (team, x, y et angle, num_markers = nombre de drapeaux capturés par team)
    - markers : liste des drapeaux capturés par le groupe (team, id = identifiant du drapeau, sector = secteur du drapeau, valid = drapeau validé par le jury ?, list = ne pas compter plusieurs fois un drapeau)

    """

    reponse = requests.get(f"{URL}/api/status")
    #récupère les données de l'état de course
    
    if reponse.status_code != 200:
        print(f"Erreur dans la récupération de drapeaux : {reponse}")
        return {}
    
    DONNEES = reponse.json()
    #la commande crée un dictionnaire qui contient les éléments du fichier
        
    return DONNEES


# In[ ]:


def maj_donnees_utilisateur(RID,DONNEE, VAL = False, TID = None):
    # RID: identifiant du registre (pour enregistrer et récupérer des données textuelles) dans [1, 5], initialisé à une chaine vide ""
    # VAL: si true, modifie ce registre pour chaque robot du groupe. Sinon (false ou paramètre all absent), modifie ce registre uniquement pour le robot faisant la requête
    # TID: si spécifié, modifie ce registre pour le robot de l’équipe TID. Si le paramètre test absent, modifie ce registre uniquement pour le robot faisant la requête
    # fichier de données sous format texte ou JSON

    """
    Met à jour les données de l'utilisateur sur le serveur
    Renvoie la réponse HTTP pour contrôle d'erreur

    """

    if TID is None :
    #Pas d'équipe précisée
        reponse = requests.post(f"{URL}/api/udta?idx={RID}&all={VAL}", data=DONNEE)
        # MAJ des données utilisateur sur les serveur

    else :
    #TID est indiqué car != False
        reponse = requests.post(f"{URL}/api/udta?idx={RID}&all={VAL}&t={TID}", data = DONNEE)
        # MAJ des données utilisateur sur les serveur


    if reponse.status_code != 200:
        print("Erreur dans l'envoie de données utilisateur")
    
    return reponse


# In[ ]:


def recuperation_donnees_utilisateur(RID, TEAM=None):
    # RID: identifiant du registre dans [1, 5]
    # TEAM: identifiant de l’équipe depuis laquelle lire le registre, [1, 5]. Si le paramètre est absent, le registre lu est celui de l’équipe faisant la requête.

    """
    Récupère les données de l'utilisateur sur le serveur
    Renvoie les données récupérées sous la forme d'un texte

    """

    if TEAM is None :
    #Pas d'équipe indiquée, je modifie le registre de mon équipe
        reponse = requests.get(f"{URL}/api/udta?idx={RID}")
        #récupère les données de l'utilisateur

    else :
    #Une équipe est indiquée
        reponse = requests.get(f"{URL}/api/udta?idx={RID}&t={TEAM}")

    if reponse.status_code != 200 :
        print(f"Erreur dans la récupération de données utilisateur : {reponse}")
        return ""

    DONNEES = reponse.text
    
    return DONNEES


# In[ ]:


def demarrage_course():

    """
    Démarre la course sur le serveur
    Renvoie la réponse HTTP pour contrôle d'erreur

    """
    
    reponse = requests.post(f"{URL}/api/start")
    #J'envoie la requête post au serveur pour démarrer la course

    if reponse.status_code != 200:
        print("Impossible de démarrer la course")

    else :
        print("La course démarre")
    
    return reponse
#renvoie un code qui indique une erreur ou non


# In[ ]:


def arreter_course():

    """
    Arrête la course sur le serveur
    Renvoie la réponse HTTP pour contrôle d'erreur

    """

    reponse = requests.post(f"{URL}/api/stop")
    #J'envoie la requete post au serveur pour arreter la course
    
    if reponse.status_code != 200:
        print("Impossible d'arrêter la course")

    else :
        print("La course est finie")
    
    return reponse
#renvoie un code qui indique une erreur ou non


# In[ ]:


def selection_drapeau(N):
    #N : numéro du drapeau désiré

    """
    Envoie au serveur le drapeau désiré
    Renvoie la réponse HTTP pour contrôle d'erreur

    """

    reponse = requests.post(f"{URL}/api/pattern?idx={N}")
    #J'envoie la requete post au serveur pour spécifier le drapeau désiré
    
    if reponse.status_code != 200:
        print("Impossible de sélectionner un drapeau")


    return reponse
#renvoie un code qui indique une erreur ou non


# In[ ]:


def recuperer_drapeau_selectionne():

    """
    Demande au serveur le drapeau désiré
    Renvoie un dictionnaire :
    - desc : nom du motif (J'ai pas l'impression que ça serve à grand chose ?)
    - markers : liste totale des drapeaux à trouver (id = identfiant du drapeau, s = secteur du drapeau, i = drapeau dans le cercle ?)

    """

    reponse = requests.get(f"{URL}/api/pattern")
    #récupère le drapeau selectionné
    
    if reponse.status_code != 200:
        print(f"Erreur dans la récupération de drapeaux : {reponse}")
        return {}
    
    DONNEES = reponse.json()
    #la commande crée un dictionnaire qui contient les éléments du fichier
        
    return DONNEES

