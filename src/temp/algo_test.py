import time
from mouvements import *
from temp.camera_class import *
from client_reseau import ClientReseau

#
robot = DeplacementsLocal()
cam = Camera()
client = ClientReseau(group_id=3) 

def update_ids_list(ids):
    """Nettoie le format de retour de la caméra (numpy ou list)"""
    if ids is None or len(ids) == 0:
        return []
    if isinstance(ids, list):
        return ids
    return ids.flatten().tolist()

def estimer_secteur(id_balise):
    """
    Tente de deviner le secteur. 
    IMPORTANT : Pour l'instant c'est 'en dur'. 
    Pour avoir les points, il faudra calculer x,y par rapport aux balises 1,2,3,4.
    """
    # Par défaut on dit A et cercle extérieur (0)
    return "A", 0 

def approche_balise(id_cible):
    """
    Approche la balise jusqu'à ~20-25cm.
    Retourne True si succès, False si échec/perte.
    """
    print(f"--- Approche de la cible {id_cible} ---")
    perte_compteur = 0
    
    while True:
        ids, angle1, angle2, distances = cam.detecte()
        ids_list = update_ids_list(ids)
        
        # 1. Vérification présence cible
        if id_cible not in ids_list:
            perte_compteur += 1
            print(f"Cible perdue ({perte_compteur}/5)...")
            if perte_compteur > 5:
                return False
            time.sleep(0.2)
            continue
        
        perte_compteur = 0 # Reset si vue
        
        # 2. Récupération infos
        idx = ids_list.index(id_cible)
        dist = distances[idx]
        ang = angle1[idx]
        
        print(f"Cible {id_cible} | Dist: {dist:.1f}cm | Angle: {ang:.1f}°")
        
        # 3. Condition d'arrêt (Zone des 20-25 cm)
        # On met 25cm comme seuil haut pour ne pas foncer dedans vu l'imprécision
        if dist < 25: 
            print("Distance cible atteinte (~20-25cm).")
            return True
            
        # 4. Asservissement (Correction trajectoire)
        # Si l'angle est trop grand, on tourne sur place
        if abs(ang) > 12: # Tolérance de 12 degrés
            sens = -1 if ang > 0 else 1 # Inverser selon le câblage de tes moteurs
            angle_rotation = max(abs(ang), 20)
            print(f"Correction angle : {angle_rotation}° (Sens {sens})")
            robot.tourne(sens * angle_rotation)
            time.sleep(0.5) 
        else:
            robot.avance(10) # Avance de 10cm
            time.sleep(0.5)

def action_validation(id_cible):
    """
    Séquence à effectuer une fois devant le drapeau :
    1. Envoyer validation au serveur
    2. Faire un 360°
    3. Se dégager
    """
    print("--- Séquence de Validation ---")
    
    # 1. Envoi Serveur
    secteur, inner = estimer_secteur(id_cible)
    #  Envoi via POST /api/marker
    ok = client.valider_capture(id_cible, secteur, inner)
    
    if ok:
        print(">>> VALIDATION REUSSIE (Serveur OK) <<<")
    else:
        print(">>> ECHEC VALIDATION (Serveur Pas content ou déjà pris) <<<")
    
    # 2. Le 360° demandé
    print("Tour complet (360°)...")
    robot.tourne(360) 
    time.sleep(1) # Petite pause pour stabiliser l'inertie
    
    # 3. Dégagement pour ne pas redétecter la même balise tout de suite
    print("Dégagement...")
    robot.avance(-15) # On recule
    time.sleep(1)
    robot.tourne(120) # On se tourne vers ailleurs pour le prochain scan
    time.sleep(1)

def main():
    print("Démarrage Algo...")
    
    # Récupérer la liste des cibles à chercher [cite: 95]
    cibles_serveur = client.recuperer_cibles()
    print(f"Ordres du serveur : {cibles_serveur}")
    
    # Si serveur vide ou éteint, liste de secours pour tester
    if not cibles_serveur:
        cibles_serveur = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

    while True:
        # --- PHASE 1 : SCAN ---
        print("\nScan environnement...")
        ids, angle1, angle2, distances = cam.detecte()
        ids_list = update_ids_list(ids)
        
        cible_choisie = None
        
        # On cherche la balise la plus proche qui est dans la liste
        if len(ids_list) > 0:
            # On trie par distance (le plus près en premier) pour éviter de chasser le fond
            # (supposant que 'distances' correspond aux 'ids')
            # On zippe pour trier
            pairs = sorted(zip(distances, ids_list))
            
            for dist, id_vu in pairs:
                # [Consigne utilisateur] : On ne prend que entre 5 et 14
                if 5 <= id_vu <= 14:
                    # On vérifie si le serveur veut ce drapeau
                    if id_vu in cibles_serveur:
                        cible_choisie = id_vu
                        break # On prend le premier valide trouvé
        
        if cible_choisie:
            print(f"Cible verrouillée : {cible_choisie}")
            succes = approche_balise(cible_choisie)
            
            if succes:
                # On lance la danse du 360 et la validation
                action_validation(cible_choisie)
                # On met à jour la liste des cibles après capture
                cibles_serveur = client.recuperer_cibles()
                break
            else:
                print("Echec approche, on réessaie plus tard.")
                #robot.avance(-10) # Petit recul de sécurité
        else:
            # Si rien vu, on tourne un peu pour scanner une autre zone
            print("Rien d'intéressant. Rotation recherche...")
            robot.tourne(45)
            time.sleep(1.5)

if __name__ == "__main__":
    main()