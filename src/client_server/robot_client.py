import asyncio
import json
from typing import Literal, Tuple
import websockets
import httpx

SERVER_PORT = 8003
SERVER_SUIVI_URL = "https://proj103.r2.enst.fr"


class Disconnected(Exception):
    def __init__(self) -> None:
        super().__init__("Le tunnel WS est déconnecté")


class WrongCapture(Exception):
    def __init__(self) -> None:
        super().__init__()


class RobotClient:
    url: str
    connection: websockets.ClientConnection | None
    viewed_flags: dict[int, Tuple[float, float]]

    def __init__(self, server_hostname: str, robot_id: int) -> None:
        """
        `server_hostname` est l'url/ip du serveur

        `robot_id` est l'id du robot (entre 1 et 5)
        """
        self.url = f"ws://{server_hostname}:{SERVER_PORT}/ws?id={robot_id}"
        self.connection = None
        self.viewed_flags = {}

    async def connect(self):
        """Connecte le robot au serveur.

        Doit être appelé le plus rapidement possible.
        """
        self.connection = await websockets.connect(self.url)
        asyncio.gather(self._ping_loop(), self._event_loop())

    async def move(self, x: float, y: float) -> None:
        raise Exception("Base class RobotClient called")

    async def capture(self, id: int, sector: int, inner: bool) -> None:
        raise Exception("Base class RobotClient called")

    async def setup(self) -> None:
        raise Exception("Base class RobotClient called")

    async def search_flags(self) -> None:
        raise Exception("Base class RobotClient called")

    def get_position(self) -> Tuple[float, float, float]:
        """
        Fonction qui doit renvoyer la position du robot: `(x, y, orientation)`.

        `x` et `y` en cm.

        `orientation` en radian dans le sens trigonométrique, avec 0 vers la droite.
        """
        raise Exception("Base class RobotClient called")

    async def send_message(self, type: str, content):
        """Envoie un message au serveur"""

        if self.connection is None:
            raise Disconnected()

        msg = {"type": type}
        if content is not None:
            msg["content"] = content

        data = json.dumps(msg)
        await self.connection.send(data)

    async def log(self, message: str):
        """Envoie une ligne de log au serveur.

        Plus précisément, envoie un message de type 'log' au serveur
        """
        await self.send_message("log", message)

    def add_viewed_flag(self, flag_id: int, x: float, y: float):
        """
        À chaque fois que le robot vois un drapeau (notamment pendant la phase de découverte),
        il doit appeler cette fonction qui en avertira le serveur.

        `x` et `y` sont la position estimé de la balise.

        Appelez cette fonction à chaque fois que vous voyez un drapeau, cette fonction se charge
        de ne pas spam le serveur inutilement.
        """

        if flag_id in self.viewed_flags:
            pos = self.viewed_flags[flag_id]
            # on prend la moyenne des positions (à surement changer)
            self.viewed_flags[flag_id] = ((x + pos[0]) / 2, (y + pos[1]) / 2)
        else:
            self.viewed_flags[flag_id] = (x, y)

    async def taskfinished(
        self,
        task: (
            Literal["deplacement"]
            | Literal["attraper_balise"]
            | Literal["setup"]
            | Literal["searchflags"]
        ),
    ):
        await self.send_message("taskfinished", task)

    async def _event_loop(self):
        assert self.connection is not None

        async for incoming in self.connection:
            try:
                msg = json.loads(incoming)
                type = msg["type"]
                content = msg["content"]

                if not isinstance(type, str):
                    raise Exception("Mauvais type")

                await self._message_received(type, content)

            except Exception as e:
                err = f"Message recu malformé: {incoming}. {e}"
                print(err)
                await self.log(err)
                raise 
                continue

    async def _message_received(self, type: str, content):
        match type:
            case "move":
                x = float(content["x"])
                y = float(content["y"])
                await self.move(x, y)
                await self.taskfinished("deplacement")

            case "capture":
                id = int(content["id"])
                sector = int(content["sector"])
                inner = bool(content["inner"])
                try:
                    await self.capture(id, sector, inner)
                    await self.taskfinished("attraper_balise")
                except WrongCapture:
                    await self.send_message("wrongcapture", id)

            case "setup":
                await self.setup()
                await self.taskfinished("setup")

            case "searchflags":
                await self.search_flags()
                await self.taskfinished("searchflags")

            case _:
                err = f"Message type inconnu: {type}"
                print(err)
                await self.log(err)

    async def _send_pos(self):
        pos = self.get_position()
        content = {"x": pos[0], "y": pos[1], "orientation": pos[2]}
        await self.send_message("position", content)

    async def _send_viewed_flags(self):
        # surement une race condition ici, c'est du python jsp trop....
        flags, self.viewed_flags = self.viewed_flags, {}

        content = [
            {"id_flag": id, "x_flag": pos[0], "y_flag": pos[1]}
            for id, pos in flags.items()
        ]
        await self.send_message("flags", content)

    async def _share_server_data(self):
        client = httpx.AsyncClient()
        try:
            list, status = await asyncio.gather(
                client.get(f"{SERVER_SUIVI_URL}/api/list"),
                client.get(f"{SERVER_SUIVI_URL}/api/status"),
            )
            await asyncio.gather(
                self.send_message("targetedflag", list.json()),
                self.send_message("status", status.json()),
            )
        except Exception as e:
            print(f"Failed to talk to serveur de suivi: {e}")

    async def _ping_loop(self):
        while True:
            await asyncio.gather(
                self.send_message("ping", None),
                self._send_pos(),
                self._send_viewed_flags(),
                self._share_server_data(),
            )
            await asyncio.sleep(1)
