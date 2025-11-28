
import threading

from simple_web.app import create_server
from manual import MotorRemote, motor_run

# Fichier de test pour un mode manuel plus simple et plus réactif 


# Création du Thread pour le web




if __name__ == "__main__":

    motor_remote = MotorRemote()

    app = create_server(motor_remote)
    web_thread = threading.Thread(target=app.run)

    stop_event = threading.Event()
    motor_thread = threading.Thread(target=motor_run ,args=(motor_remote,stop_event))


    print("WEB START")

    try:
        print("Arrêt demandé")

        web_thread.start()
        motor_thread.start()

        while True:
            pass # Pour attendre


    except KeyboardInterrupt:

        stop_event.set()

        motor_thread.join()

    print("MAIN STOP")
            