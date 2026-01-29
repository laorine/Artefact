import time

from mouvements import *
from camera_class import *
from client_reseau import ClientReseau
from triangulation2 import *
from pos_objet import *

class RobotAutonome:
    def __init__(self):
        self.robot = Deplacements()
        self.cam = Camera()
        self.client = ClientReseau(group_id=3) 
        self.actif = True
        self.verrou = threading.Lock()
        self.thread_envoi = threading.Thread(target=self.tache_envoi_position)

    def update_ids_list(self, ids):
        if ids is None or len(ids) == 0:
            return []
        if isinstance(ids, list):
            return ids
        return ids.flatten().tolist()

    def estimer_secteur(self):
        x,y,theta = self.robot.get_position()
        secteur = secteur2((x,y))
        r = math.sqrt(x**2 + y**2)
        if r >= 130:
            inner = 0 # 0 = exterieur
        else:
            inner = 1
        return secteur, inner
    
    def mise_a_jour_pos(self):
        position = triangulation_camera(self.cam, self.robot)
        if position:
            self.verrou.acquire()
            try:
                current_pos = self.robot.get_position()
                #theta_actuel = current_pos[2]#pour l'instant triangulation ne renvoie que x et y
                
                self.robot.set_position(position[0], position[1], position[2])
            finally:
                
                self.verrou.release()
    
    def tache_envoi_position(self):
        """Envoie la position au serveur toutes les secondes"""
        while self.actif:
            self.verrou.acquire()
            try:
                pos = self.robot.get_position()
                x, y, theta = pos[0], pos[1], pos[2]
            finally:
                self.verrou.release()

            self.client.envoyer_position(x, y, theta)
            
            time.sleep(1)
            

    def approche_balise(self, id_cible):
        """
        Approche la balise jusqu'à environ 20 cm
        Retourne True si succès False sinon
        """
        print(f"Approche de la cible {id_cible}")
        perte_compteur = 0

        while self.actif:
            ids, angle1, angle2, distances = self.cam.detecte()
            ids_list = self.update_ids_list(ids)
            
            if id_cible not in ids_list:
                perte_compteur += 1
                print(f"Cible perdue")
                if perte_compteur > 5 :
                    return False
                else :continue
            dists_flat = np.array(distances).flatten()
            ang_flat = np.array(angle1).flatten()

            perte_compteur = 0
            idx = ids_list.index(id_cible)
            dist = float(dists_flat[idx])
            ang = float(ang_flat[idx])
            
            print(f"Cible {id_cible} | Dist: {dist:.1f}cm | Angle: {ang:.1f}°")
            
            #condition arret
            if dist < 28: 
                print("Distance cible atteinte")
                return True
                
            # Si l'angle est trop grand, on tourne sur place
            if abs(ang) > 12:
                sens = -1 if ang > 0 else 1
                angle_rotation = abs(ang)
                print(f"Correction angle : {angle_rotation} (Sens {sens})")
                self.robot.tourne(sens * angle_rotation)
                time.sleep(0.5) 
            else:
                self.robot.avance(10) 
                time.sleep(0.5)

    def action_validation(self, id_cible):
        
        print("Séquence de Validation ")
        
        # envoi Serveur
        secteur, inner = self.estimer_secteur()
        ok = self.client.valider_capture(id_cible, secteur, inner)
        
        if ok:
            print("VALIDATION REUSSIE")
        else:
            print("ECHEC VALIDATION")
        
        self.robot.tourne(360) 
        time.sleep(1)
        
        self.robot.avance(-15)
        time.sleep(1)
        self.robot.tourne(120)
        time.sleep(1)

    def start(self):
        print("Démarrage Algo")

        self.thread_envoi.start()

        try :
            
            self.mise_a_jour_pos()
            """
            old_x, old_y, old_a = self.robot.get_position()
            y = -90
            x = -20
            angle = math.degrees(math.atan2(y - old_y, x - old_x)) - old_a
            angle = ((angle + 180) % 360) -180 # on normalise l'angle
            print("angle",angle)  # angle en degré

            dist = math.sqrt((old_x - x)**2 + (old_y - y)**2)
            print("dist",dist)

            self.robot.tourne(angle) 
            self.robot.avance(dist) """
            pos = triangulation_camera(self.cam, self.robot)
            print("POS1 :")
            print(pos)
            liste_pos_drapeau, pos2 = recherche_drapeau(self.cam, self.robot)
            print("DRAPEAU : ")
            print(liste_pos_drapeau)
            print("POS2 :")
            print(pos2)
            """
            liste_pos_drapeau = recherche_drapeau(self.cam, self.robot)
            print(liste_pos_drapeau)
            cibles_serveur = self.client.recuperer_cibles()
            print(f"Ordres du serveur : {cibles_serveur}")
            
            # liste pour tester si serveur renvoie rien
            if not cibles_serveur:
                cibles_serveur = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

            while self.actif:
                print("\nScan environnement")
                ids, angle1, angle2, distances = self.cam.detecte()
                ids_list = self.update_ids_list(ids)
                
                cible_choisie = None
                
                if len(ids_list) > 0:
                    # On trie par distance 
                    pairs = sorted(zip(distances, ids_list))
                    
                    for dist, id_vu in pairs:
                        if 5 <= id_vu <= 14:
                            if id_vu in cibles_serveur:
                                cible_choisie = id_vu
                                break 
                
                if cible_choisie:
                    print(f"Cible choisie : {cible_choisie}")
                    succes = self.approche_balise(cible_choisie)
                    
                    if succes:
                        self.action_validation(cible_choisie)
                        cibles_serveur = self.client.recuperer_cibles()
                        break
                    else:
                        print("Echec approche")
                    
                else:
                    print("Nouvelle rotation de recherche")
                    self.robot.tourne(35)
                    time.sleep(1.5)
                """

        except KeyboardInterrupt:
            print("Arrêt utilisateur détecté")
        finally:
            # Procédure d'arrêt propre
            self.actif = False 
            if self.thread_envoi.is_alive():
                self.thread_envoi.join(timeout=2)
            print("Fin du programme")


if __name__ == "__main__":
    robot = RobotAutonome()
    robot.start()