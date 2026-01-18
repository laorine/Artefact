
import threading
import time

from simple_web.app import create_server
from manual import MotorThread

from temp import algo_test
from client_server.myclient import start_client

import asyncio


# Fichier de test pour un mode manuel plus simple et plus réactif 

if __name__ == "__main__":

    stop_event = threading.Event()
    motor = MotorThread(stop_event)

    app = create_server(motor)
    web_thread = threading.Thread(target=lambda : app.run(host='0.0.0.0', port=5000))

    print("WEB START")

    try:
        print("Arrêt demandé")

        web_thread.start()
        motor.start()

        while motor.get_web_control():
            pass # Pour attendre

        stop_event.set()
        motor.join()

        del motor


        # Démarage de la connexion avec le serveur commun
        asyncio.run(start_client())
        
            #robot = algo_test.RobotAutonome()
            #robot.start()
            

    except KeyboardInterrupt:
        stop_event.set()

        

    print("MAIN STOP")
            