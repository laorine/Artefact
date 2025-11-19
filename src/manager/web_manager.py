
import threading

from web_serveur.app import create_server
from users.web_user import WebUser

# Thread spécial pour le serveur web
class WebServer(threading.Thread):

    def __init__(self,global_infos,view, event_queue):
        super().__init__()
        
        self.global_infos = global_infos
        self.event_queue = event_queue
        # pas de event_stop car le serveur Flask s'arrête avec CTRL-C

        self.user = WebUser(global_infos,view)

        # --- Mise en place du serveur ---

        self.app = create_server(self)  # mettre view 


    def run(self):
        print("THREAD WEB running")
        self.app.run(host='0.0.0.0', port=5000)
        print("fin web")

    def do(self,fonction,*args,**kwargs):      # Attention ICI (Est ce bien fait ?)
        if self.global_infos.get_nb_events() == 0 : #and self.global_infos.get_is_web_controled(): # On laisse la web faire ce qu'il veut 

            fonction(*args,**kwargs)

            events = self.user.send_events()

            self.global_infos.set_nb_events(len(events))
            for event in events:
                print("WEB MANAGER : push event", event)
                self.event_queue.put(event) # Publication des events


        
