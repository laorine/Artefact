from robot_client import RobotClient
import asyncio

IP_SERVER = "[2a09:6847:fa10:1410::288]"
ID = 3

x = 10
y = 20
theta = 45



class MyRobotClient(RobotClient):
    def __init__(self):
        super().__init__(IP_SERVER, ID) # remplacer ip_serveur et id par les bons trucs (ip_serveur obtenu par une variable d'environment par exemple)

    def get_position(self):
        # ici, vous devez renvoyer la position du robot
        # le format est expliqué dans la documentation de cette fonction
        print("envoi de position")
        return (x,y,theta)

    async def move(self, x: float, y: float):
        # ici, votre code pour faire bouger le robot jusqu'en (x, y)
        # lorsque cette fonction termine, le serveur est informé que vous êtes arrivés aux bonnes coordonnées

        await self.log(f"avance à la position x: {x}, y: {y}")

    async def capture(self, id: int, sector: int, inner: bool):
        # ici, votre code pour que le robot aille capturer la balise indiquée
        # lorsque cette fonction termine, le serveur est informé que vous avez fini de capturer la balise

        # si le serveur de suivi n'accepte pas la capture de la balise, vous devez raise WrongCapture()
        await self.log(f"capture")


    async def setup(self) -> None:   
        await self.log(f"setup")

    async def search_flags(self) -> None:
        await self.log(f"search_flag")



async def main():
    robot_client = MyRobotClient()
    await robot_client.connect() # connecter votre robot au serveur


    while True:
        await asyncio.sleep(1)
        #await robot_client.log("les choses marchent et fonctionnent") # pour envoyer des logs sur le serveur

    #robot_client.add_viewed_flag(5, x, y) # à chaque fois que votre robot voit un drapeau (pendant la phase de recherche)



if __name__ == "__main__":
    asyncio.run(main())
