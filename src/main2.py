
import threading
import queue
import time
import cv2


from manage import *
from process_manager import *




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
    frame_queue = queue.Queue(maxsize=1)

    infos_queue = queue.Queue(maxsize=5)



    # USER

    # MANAGER

    # COMPUTER

    # CAMERA

    # TELEMETRIE



    stop_event = threading.Event()


    camera_thread = CameraCaptureThread(frame_queue, stop_event)
    telemetry_thread = TelemetryCaptureThread(infos_queue, stop_event)
    
    camera_thread.start()
    telemetry_thread.start()

    manager = Manager()

    try:
        manager.run()
        
    except KeyboardInterrupt:
        print("Arrêt demandé")


    stop_event.set()
    print("set stop")

    def queue_empty(queue):
        while not queue.empty():
            try:
                queue.get_nowait()
            except queue.Empty:
                break
    # On vide toutes les queues pour éviter les problèmes
    queue_empty(frame_queue)
    queue_empty(infos_queue)
    print("queue empty")


    camera_thread.join()
    print("join camera")

    telemetry_thread.join()
    print("join telemetry")
    print("Threads terminés proprement.")

if __name__ == "__main__":
    main()

    