
import threading

from users.bot_user import BotUser


class BotThread(threading.Thread): 

    def __init__(self,global_infos,view, event_queue, stop_event):
        super().__init__()
        self.user = BotUser(view)
        
        self.global_infos = global_infos
        self.event_queue = event_queue
        self.stop_event = stop_event


    def run(self):
        while not self.stop_event.is_set():
            #print("BOT THREAD")

            #print(self.global_infos.get_nb_events())

            # gérer les erreurs d'event ici ?

            if self.global_infos.get_nb_events() == 0 and not self.global_infos.get_is_web_controled():
                #print("user "+self.user.name +"is thinking")
                self.user.think()
                events = self.user.send_events()
                
                self.global_infos.set_nb_events(len(events))
                for event in events:
                    print("BOT MANAGER : push event", event)
                    self.event_queue.put(event) # Publication des events
