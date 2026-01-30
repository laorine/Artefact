import asyncio
import math
import threading

from temp.mouvements import Deplacements
from temp.camera_class import Camera
from temp.client_reseau import ClientReseau
from temp.triangulation2 import triangulation_camera
from temp.pos_objet import *
from ..view import view


from .robot_client import RobotClient, WrongCapture

IP_SERVER = "[2a09:6847:fa10:1410::288]" #"172.17.83.72" # 
ID = 3


def start_async(fn):
    def f ():
        asyncio.run(fn())

    return f

class Robot(RobotClient):
    def __init__(self):
        super().__init__(IP_SERVER, ID)

        self.deplacement = Deplacements()
        self.cam = Camera()
        self.api = ClientReseau(group_id=ID) 

        self.actif = True
        self.verrou = threading.Lock()
        self.thread_envoi = threading.Thread(target=start_async(self.tache_envoi_position))



    async def tache_envoi_position(self):
        print("test threat")
        """Envoie la position au serveur toutes les secondes"""
        while self.actif:
            self.verrou.acquire()
            try:
                pos = self.deplacement.get_position()
                x, y, theta = pos[0], pos[1], pos[2]
            finally:
                self.verrou.release()
            self.api.envoyer_position(x, y, theta)
            
            await asyncio.sleep(1)

    def chgt_pos(self, pos):
        if pos:
            self.verrou.acquire()
            try:
                #current_pos = self.deplacement.get_position()
                #theta_actuel = current_pos[2]
                
                self.deplacement.set_position(pos[0], pos[1], pos[2])
                view["position"] = (pos[0], pos[1])
            finally:
                
                self.verrou.release()


    async def mise_a_jour_pos(self):
        position = await triangulation_camera(self.cam, self.deplacement)
        if position:
            self.verrou.acquire()
            try:
                #current_pos = self.deplacement.get_position()
                #theta_actuel = current_pos[2]
                
                self.deplacement.set_position(position[0], position[1], position[2])
            finally:
                
                self.verrou.release()



    ### --- Surchage du client ---

    def get_position(self):
        """ Renvoie la position du robot : (x,y,angle) """
        #print("get_position")
        self.verrou.acquire()
        try:
            return self.deplacement.get_position()
        finally:
            self.verrou.release()



    async def move(self, x: float, y: float):
        """ Avance le robot en (x,y) """

        await self.log(f"start : move x = {x}, y = {y}")


        old_x, old_y, old_a = self.get_position()

        angle = math.degrees(math.atan2(y - old_y, x - old_x)) - old_a
        angle = ((angle + 180) % 360) -180 # on normalise l'angle
        #print("angle",angle)  # angle en degré

        dist = math.sqrt((old_x - x)**2 + (old_y - y)**2)
        #print("dist",dist)

        await self.deplacement.tourne(angle) 
        await self.deplacement.avance(dist) 


        await self.log(f"end : move x = {x}, y = {y}")

    def trouver_pos_drapeau(self, id, sector, inner):
        x,y = None,None
        for i,drapeau in enumerate(self.LISTE_DRAPEAU_CAPTURE):
            if drapeau is not None and i == id-5:
                x,y = drapeau[0], drapeau[1]
        return x,y


    async def capture(self, id: int, sector: int, inner: bool):
        """ Action de capture de la balise 'id' dans le secteur 'sector' et d'interieur 'inner' """

        await self.log(f"start : capture")
        angle = 67.5 - sector * 45
        balise_dist = 20 if inner else 150
        target_dist = 50 if inner else 120

        x_balise = balise_dist * math.cos(math.radians(angle))
        y_balise = balise_dist * math.sin(math.radians(angle))

        x = target_dist * math.cos(math.radians(angle))
        y = target_dist * math.sin(math.radians(angle))

        await self.move(x,y)
        
        is_ok = self.api.valider_capture(id, sector, inner)

        if is_ok:
            print("VALIDATION REUSSIE")
        else:
            print("ECHEC VALIDATION")
            raise WrongCapture()

        await self.deplacement.tourne(360) # Danse du robot
        await asyncio.sleep(1)

        await self.log(f"end : capture")


    async def setup(self) -> None:
        """ Initialisation du robot : calcul de position initiale """
        await self.log(f"start : setup")

        # Placement au centre du cercle
        await self.deplacement.avance(90)

        # Détection de la position
        await self.mise_a_jour_pos()


        await self.log(f"end : setup")

    async def search_flags(self) -> None:
        """ Scan de la zone pour trouver des balises """

        await self.log(f"start : search_flag")
        liste_pos_drapeau, pos = await recherche_drapeau(self.cam, self.deplacement)
        self.chgt_pos(pos)
        self.LISTE_DRAPEAU_CAPTURE = liste_pos_drapeau

        for i, elt in enumerate(liste_pos_drapeau) :
            if elt is not None :
                self.add_viewed_flag(i+5, elt[0], elt[1])

                for flag_deja_vu in view["flag"]:
                    if flag_deja_vu[0] == i+5:
                        view["flag"].append([i+5, elt[0], elt[1]])

        await self.log(f"end : search_flag")




async def start_client():

    client = Robot()
    await client.connect() # connecter votre robot au serveur
    client.thread_envoi.start()

    while True:
        await asyncio.sleep(1)
        #await client.log(f"message")



### Tests 
if __name__ == "__main__":

    # faux Robot pour les test
    class Robot_fake:
        def get_position(self):
            print("get_position")

        def avance(self):
            print("avance")
            


    asyncio.run(start_client())
