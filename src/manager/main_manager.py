import time
import queue
import threading


import manager.user_manager as user_manager
import manager.event_manager as event_manager
import manager.process_manager as process_manager





INIT_WEB = True

class GlobalInfos:
    def __init__(self):
        self.is_running = True
        self.is_web_controled = INIT_WEB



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

class Manager:
    def __init__(self):
        self.event_queue = queue.Queue(maxsize=5)  # size min > 2
        self.data_queue = queue.Queue() # max size
        self.global_infos = GlobalInfos()
        self.shared_view = SharedView()


        self.user_manager = user_manager.UserManager(self.global_infos, self.shared_view, self.event_queue)
        self.event_manager = event_manager.EventManager(self.global_infos,self.event_queue,self.data_queue)
        self.process_manager = process_manager.ProcessManager(self.shared_view, self.data_queue)

     
    def run(self):


        # faire partir le thread du web 


        while self.global_infos.is_running:
            #time.sleep(1)
            print("new manager step ")
            self.user_manager.run()

            self.event_manager.run()

            self.process_manager.run()

        




        print("stop manager")