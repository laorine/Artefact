

import threading
import queue
import time

from Camera.camera_class import Camera

class ProcessManager(threading.Thread):
    def __init__(self,global_infos, shared_view,data_queue,frame_queue,infos_queue,stop_event):
        super().__init__()
        self.data_queue = data_queue
        self.frame_queue = frame_queue
        self.infos_queue = infos_queue

        self.stop_event = stop_event

        self.global_infos = global_infos
        self.shared_view = shared_view


        self.camera = Camera()






    def run(self):
        while not self.stop_event.is_set():
            print("PROCESS")
        


            # --- Gestion retour Event ---
            try:
                data = self.data_queue.get_nowait()
                print("PROCESS MANAGER : ",data)

                #print(self.global_infos.get_nb_events())
                self.global_infos.set_nb_events(self.global_infos.get_nb_events() -1)
            except queue.Empty:
                print("pas de data")


            # --- Gestion camera --- 

            #print(self.camera.frame())


            id_list, angle1_list, angle2_list, dist_list = self.camera.detecte()
            print(id_list, angle1_list, angle2_list, dist_list)

            
                

                
