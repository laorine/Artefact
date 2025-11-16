
import threading
import queue
import time
import cv2


from manage import *

class User:

    def __init__(self, name):
        self.name = name
        self.notify = None

    def set_notify(self, notify):
        self.notify = notify


class Webuser(User):
    def __init__(self):
        super().__init__("web")

    def run(self):      # on l'appelle run mais c'est plutot une étape
        print("app.run()")
        # app.run()



class Botuser(User):
    def __init__(self):
        super().__init__("bot")

        self.nb = 0

    def run(self):      # on l'appelle run mais c'est plutot une étape
        print(self.name + " run (notify)" + str(self.nb))
        if self.nb == 5:
            self.notify("STOP",None)
        else:
            self.notify("PRINT",{"value":self.nb})
            self.nb +=1

# Ce que le USER connait
class SharedView:
    def __init__(self):
        self.lock = threading.Lock()
        self.x = 0
        self.y = 0
        self.angle = 0

    def fupdate(self,f):
        with self.lock:
            x, y, angle = f(self.x,self.y,self.angle)
            self.x = x
            self.y = y
            self.angle = angle

    
    def update(self, x, y, angle):
        with self.lock:
            self.x = x
            self.y = y
            self.angle = angle
    
    def get(self):
        with self.lock:
            return self.x, self.y, self.angle
        

class UserThread(threading.Thread):
    def __init__(self, event_queue, stop_event, shared_view, user):
        super().__init__()
        self.event_queue = event_queue
        self.stop_event = stop_event
        self.shared_view = shared_view
        self.user = user

        user.set_notify(self.notify)


    def notify(self,event,data):
        self.event_queue.put((self.user.name,event,data))

    def run(self):
        while not self.stop_event.is_set():
                
            self.user.run()     # effectu une étape du bot

            time.sleep(0.1)  # Simule durée du traitement


class ProcessingThread(threading.Thread):
    def __init__(self, frame_queue, stop_event, shared_position):
        super().__init__()
        self.frame_queue = frame_queue
        self.stop_event = stop_event
        self.shared_position = shared_position

    def run(self):
        while not self.stop_event.is_set():
            try:
                frame = self.frame_queue.get(timeout=0.5)
                # Exemple simple de traitement : conversion en niveaux de gris
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

                # Mise à jour fictive de la position du robot (à remplacer par la détection ArUco)
                def f (x,y,angle):
                    return x+1,y+2,angle+3
                #self.shared_position.fupdate(f)
                self.shared_position.update(x=42 + frame[0][0][0], y=24, angle=90)

                # Afficher l’image pour contrôle visuel (optionnel)
                #cv2.imshow("Traitement", gray)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    self.stop_event.set()

                #time.sleep(0.05)  # Simule durée du traitement

            except queue.Empty:
                continue
        cv2.destroyAllWindows()


class CameraCaptureThread(threading.Thread):
    def __init__(self, frame_queue, stop_event):
        super().__init__()
        self.frame_queue = frame_queue
        self.stop_event = stop_event
        self.cap = cv2.VideoCapture(0)

    def run(self):
        while not self.stop_event.is_set():
            ret, frame = self.cap.read()
            if not ret:
                continue
            # Vider la queue pour ne garder que la frame la plus récente
            while not self.frame_queue.empty():
                try:
                    self.frame_queue.get_nowait()
                except queue.Empty:
                    break
            self.frame_queue.put(frame)
        self.cap.release()


class TelemetryCaptureThread(threading.Thread):
    def __init__(self, frame_queue, stop_event):
        super().__init__()
        self.frame_queue = frame_queue
        self.stop_event = stop_event

    def run(self):
        while not self.stop_event.is_set():
            
            data = 0
            #self.frame_queue.put(data)




def main():

    # Il vaut mieux que maxsize=1 non ? 
    event_queue = queue.Queue(maxsize=1)

    data_queue = queue.Queue(maxsize=3)

    frame_queue = queue.Queue(maxsize=1)

    infos_queue = queue.Queue(maxsize=5)



    # USER

    # MANAGER

    # COMPUTER

    # CAMERA

    # TELEMETRIE



    stop_event = threading.Event()

    shared_view = SharedView()

    bot_user = Botuser()



    bot_thread = UserThread(event_queue, stop_event, shared_view, bot_user)
    processing_thread = ProcessingThread(data_queue, stop_event, shared_view)
    camera_thread = CameraCaptureThread(frame_queue, stop_event)
    telemetry_thread = TelemetryCaptureThread(infos_queue, stop_event)
    
    processing_thread.start()
    camera_thread.start()
    telemetry_thread.start()
    bot_thread.start()  # On start le bot en dernier parce qu'il dirige tout

    manage = Manage(event_queue,data_queue)

    try:

        manage.run()
        print("stop manager")
        
    except KeyboardInterrupt:
        print("Arrêt demandé")


    stop_event.set()
    print("set stop")

    def queue_empty(queue):
        while not event_queue.empty():
            try:
                event_queue.get_nowait()
            except queue.Empty:
                break
    # On vide toutes les queues pour éviter les problèmes
    queue_empty(event_queue)
    queue_empty(data_queue)
    queue_empty(frame_queue)
    queue_empty(infos_queue)
    print("queue empty")

    bot_thread.join()
    print("join bot")

    processing_thread.join()
    print("join processing")

    camera_thread.join()
    print("join camera")

    telemetry_thread.join()
    print("join telemetry")
    print("Threads terminés proprement.")

if __name__ == "__main__":
    main()

    