import threading
from server_web.app import app, set_web_user


class WebUser():
    def __init__(self,view,notify):
        self.view = view
        self.notify = notify


    def print(self,val):
        self.notify("web","PRINT",{"value":val})


class WebThread(threading.Thread):
    def __init__(self, web_user):
        super().__init__()
        

        set_web_user(web_user)

    def run(self):
        print("thread web running")
        app.run(host='0.0.0.0', port=5000)
        print("fin web")



class Bot:
    def __init__(self,view,notify):
        self.view = view
        self.notify = notify
        self.nb = 0

    def run(self):
        if self.nb == 5:
            self.notify("bot","STOP",None)
        else:
            self.notify("bot","PRINT",{"value":self.nb})
            self.nb += 1
            


class UserManager:
    def __init__(self, global_infos,shared_view, event_queue):
        self.global_infos = global_infos
        self.shared_view = shared_view
        self.event_queue = event_queue

        self.bot = Bot(shared_view,self.notify)

        if global_infos.is_web_controled:

            web_user = WebUser(self.shared_view,self.notify)

            web_thread = WebThread(web_user)
            web_thread.start()

    
    def notify(self,name,event,data):
        self.event_queue.put((name,event,data))


    def run(self):
        if not self.global_infos.is_web_controled:
            print("user action")
            self.bot.run()
        else:
            print("web user controle")
            
            
