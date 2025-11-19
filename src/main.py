
import threading
import queue
import cv2


from manager.bot_manager import BotThread
from manager.web_manager import WebServer
from manager.event_manager import EventManager
from manager.process_manager import ProcessManager

from manager.motor_manager import MotorData, MotorThread



# A mettre ailleurs plus tard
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

# A mettre ailleurs plus tard
class TelemetryCaptureThread(threading.Thread):
    def __init__(self, frame_queue, stop_event):
        super().__init__()
        self.frame_queue = frame_queue
        self.stop_event = stop_event

    def run(self):
        while not self.stop_event.is_set():
            
            data = 0
            #self.frame_queue.put(data)


INIT_WEB = True

class GlobalInfos:
    def __init__(self):
        self.lock = threading.Lock()
        self.is_running = True
        self.is_web_controled = INIT_WEB
        self.nb_events = 0

    def set_nb_events(self, value):
        with self.lock:
            self.nb_events = value


    def get_is_running(self):
        with self.lock:
            return self.is_running
        
    def set_is_running(self,bool):
        with self.lock:
            self.is_running = bool

    def get_nb_events(self):
        with self.lock:
            return self.nb_events
        
    def get_is_web_controled(self):
        with self.lock:
            return self.is_web_controled
        
    def switch_web_controled(self):
        with self.lock:
            self.is_web_controled = not self.is_web_controled



# Ce que le USER connait
class SharedView:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.angle = 0

    def fupdate(self,f):
            x, y, angle = f(self.x,self.y,self.angle)
            self.x = x
            self.y = y
            self.angle = angle

    
    def update(self, x, y, angle):
            self.x = x
            self.y = y
            self.angle = angle
    
    def get(self):
        return self.x, self.y, self.angle


def queue_empty(queue):
    """Vide les queues pour éviter les blocages"""
    while not queue.empty():
        try:
            queue.get_nowait()
        except queue.Empty:
            break

def main():

    # Configuration des threads
    event_queue = queue.Queue(maxsize=5)  # size min > 2
    data_queue = queue.Queue(maxsize=5) # max size
    frame_queue = queue.Queue(maxsize=1)
    infos_queue = queue.Queue(maxsize=5)

    stop_event = threading.Event()

    global_infos = GlobalInfos()
    shared_view = SharedView()


    bot_manager = BotThread(global_infos, shared_view, event_queue, stop_event)
    web_manager = WebServer(global_infos, shared_view, event_queue)

    data_motors = MotorData()
    
    motors_thread = MotorThread(data_motors,stop_event)


    event_manager = EventManager(data_motors,global_infos,event_queue,data_queue)

    process_manager = ProcessManager(global_infos, shared_view, data_queue,frame_queue,infos_queue,stop_event)
    camera_thread = CameraCaptureThread(frame_queue, stop_event)
    telemetry_thread = TelemetryCaptureThread(infos_queue, stop_event)
    
    motors_thread.start()

    bot_manager.start()
    web_manager.start()

    process_manager.start()
    camera_thread.start()
    telemetry_thread.start()

    

    try:
        while global_infos.get_is_running():
            event_manager.run()

    except KeyboardInterrupt:
        print("Arrêt demandé")


    stop_event.set()    # Arret des threads
    print("set stop")

    
    # On vide toutes les queues pour éviter les problèmes
    queue_empty(event_queue)
    queue_empty(data_queue)
    queue_empty(frame_queue)
    queue_empty(infos_queue)
    print("queue empty")



    motors_thread.join()

    bot_manager.join()
    web_manager.join()

    process_manager.join()
    camera_thread.join()
    telemetry_thread.join()

    print("Threads terminés proprement.")

if __name__ == "__main__":
    print("START")
    main()

    