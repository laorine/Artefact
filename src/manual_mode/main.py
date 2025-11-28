
import threading

from simple_web.app import create_server
from manual import MotorThread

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

        while True:
            if not motor.get_web_control():
                # appeler BOT
                print("LE BOT PREND LA MAIN")
            pass # Pour attendre

    except KeyboardInterrupt:

        stop_event.set()

        motor.join()

    print("MAIN STOP")
            