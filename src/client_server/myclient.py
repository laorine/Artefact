import asyncio
import math

from temp.mouvements import Deplacements
from temp.camera_class import Camera
from temp.client_reseau import ClientReseau
from .robot_client import RobotClient, WrongCapture

IP_SERVER = "[2a09:6847:fa10:1410::288]" #"172.17.83.72" # 
ID = 3


class Robot(RobotClient):
    def __init__(self):
        super().__init__(IP_SERVER, ID)

        self.deplacement = Deplacements()
        self.cam = Camera()
        self.api = ClientReseau(group_id=ID) 


    def get_position(self):
        """ Renvoie la position du robot : (x,y,angle) """
        print("get_position")

        ### A compléter avec les calculs de trigo ...
        return self.deplacement.get_position()


    async def move(self, x: float, y: float):
        """ Avance le robot en (x,y) """

        await self.log(f"start : move x = {x}, y = {y}")


        old_x, old_y, old_a = self.get_position()

        angle = -old_a + math.degrees(math.atan2(y - old_y, x - old_x))
        angle = ((angle + 180) % 360) -180 # on normalise l'angle
        print("angle",angle)  # angle en degré

        dist = math.sqrt((old_x - x)**2 + (old_y - y)**2)
        print("dist",dist)

        self.deplacement.tourne(angle) 
        self.deplacement.avance(dist) 

        await self.log(f"end : move x = {x}, y = {y}")


    async def capture(self, id: int, sector: int, inner: bool):
        """ Action de capture de la balise 'id' dans le secteur 'sector' et d'interieur 'inner' """

        await self.log(f"start : capture")

        is_ok = self.api.valider_capture(id, sector, inner)

        if is_ok:
            print("VALIDATION REUSSIE")
        else:
            print("ECHEC VALIDATION")
            raise WrongCapture()

        self.deplacement.tourne(360) # Danse du robot
        await asyncio.sleep(1)

        await self.log(f"end : capture")


    async def setup(self) -> None:
        """ Initialisation du robot : calcul de position initiale """
        
        await self.log(f"start : setup")

        # Placement au centre du cercle
        self.deplacement.avance(75)

        # TODO : Ici mettre code de la détection de postion 
        STEP = 8 
        for _ in range(STEP):
            self.deplacement.tourne(360/STEP)
            await asyncio.sleep(1)


        await self.log(f"end : setup")

    async def search_flags(self) -> None:
        """ Scan de la zone pour trouver des balises """

        await self.log(f"start : search_flag")

        STEP = 8 

        for _ in range(STEP):
            self.deplacement.tourne(360/STEP)
            await asyncio.sleep(1)

            # si drapeau détecté alors appeler : self.add_viewed_flags(id_flag,pos_x,pos_y)

        await self.log(f"end : search_flag")




async def start_client():

    client = Robot()
    await client.connect() # connecter votre robot au serveur

    while True:
        await asyncio.sleep(1)
        await client.log(f"message")



### Tests 
if __name__ == "__main__":

    # faux Robot pour les test
    class Robot_fake:
        def get_position(self):
            print("get_position")

        def avance(self):
            print("avance")
            


    asyncio.run(start_client())
