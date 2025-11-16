import threading
from server_web.app import app, set_web_user
from users.web_user import WebUser
from users.bot_user import BotUser


            
# Thread spécial pour le serveur web
class WebThread(threading.Thread):
    def __init__(self, web_user):
        super().__init__()
        set_web_user(web_user)

    def run(self):
        print("thread web running")
        app.run(host='0.0.0.0', port=5000)
        print("fin web")

# Gestion des communication selon utilisateurs
class UserManager:
    def __init__(self, global_infos,shared_view, event_queue):
        self.global_infos = global_infos
        self.shared_view = shared_view
        self.event_queue = event_queue


        self.bot_user = BotUser(self.shared_view,self.notify)

        if global_infos.is_web_controled:

            web_user = WebUser(self.global_infos,self.shared_view,self.notify)
            web_thread = WebThread(web_user)
            web_thread.start()

    
    def notify(self,name,event,data):
        print("sent event in queue")
        self.event_queue.put((name,event,data))


    def run(self):
        if not self.global_infos.is_web_controled:
            print("user action")
            self.bot_user.run()
        else:
            print("web user controle")
            
            
