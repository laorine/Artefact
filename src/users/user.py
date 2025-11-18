
import threading
import time

class User:
    def __init__(self,name,view):
        self.name = name
        self.view = view
        self.events = []

    def add_event(self,event,data):
        self.events.append((self.name,event,data))
    
    def send_events(self): 
        #print("event sent by "+ self.name , self.events)
        events = self.events
        self.events = []    # réinitialisation de la liste (à voir si saugarde) 
        return events


class BotUser(User):

    def __init__(self, view):
        super().__init__("bot", view)

        self.nb = 0
    
    def think(self):
        #print("bot is thinking")
        time.sleep(1)
        if self.nb == 5:
             self.add_event("SWITCH_USER",None)
             self.nb = 0
        else:
            self.add_event("PRINT",{"value":self.nb})
            self.nb +=1

        


class BotThread(threading.Thread): 

    def __init__(self,global_infos,view, event_queue, stop_event):
        super().__init__()
        self.user = BotUser(view)
        
        self.global_infos = global_infos
        self.event_queue = event_queue
        self.stop_event = stop_event


    def run(self):
        while not self.stop_event.is_set():
            #print(self.global_infos.get_nb_events())

            # gérer les erreurs d'event ici ?

            if self.global_infos.get_nb_events() == 0 and not self.global_infos.get_is_web_controled():
                #print("user "+self.user.name +"is thinking")
                self.user.think()
                events = self.user.send_events()
                
                self.global_infos.set_nb_events(len(events))
                for event in events:
                    self.event_queue.put(event) # Publication des events



# ------------------ WebUser ----------------

from flask import Flask, render_template, request, redirect, url_for, session
from flask import jsonify




class WebUser(User):
    def __init__(self,global_infos, view):
        super().__init__("web", view)
        self.global_infos = global_infos  
    
    def print(self,val):
        self.add_event("PRINT",{"value":val})

    def switch(self):
        self.add_event("SWITCH_USER",None)

         



# Thread spécial pour le serveur web
class WebServer(threading.Thread):

    def __init__(self,global_infos,view, event_queue):
        super().__init__()
        
        self.global_infos = global_infos
        self.event_queue = event_queue
        # pas de event_stop car le serveur Flask s'arrête avec CTRL-C

        self.user = WebUser(global_infos,view)

        # --- Mise en place du serveur ---
        self.app = Flask(__name__)
        self.init_server()


    def run(self):
        print("thread web running")
        self.app.run(host='0.0.0.0', port=5000)
        print("fin web")

    def do(self,fonction,*args,**kwargs):      # Attention ICI (Est ce bien fait ?)
        #if self.global_infos.get_nb_events() == 0 : #and self.global_infos.get_is_web_controled(): # On laisse la web faire ce qu'il veut 

            fonction(*args,**kwargs)

            events = self.user.send_events()

            self.global_infos.set_nb_events(len(events))
            for event in events:
                print("push event", event)
                self.event_queue.put(event) # Publication des events


    # --- Gestion des taches du serveur 
    def init_server(self):
        self.app.secret_key = 'le_mot_de_passe_secret_a_changer'
        self.PASSWORD = "2593" 
        

        # login
        @self.app.route('/login', methods=['GET', 'POST'])
        def login():
            if request.method == 'POST':
                if request.form['password'] == self.PASSWORD:
                    session['authentifie'] = True
                    return redirect(url_for('index'))
                return render_template('login.html', erreur="Mot de passe incorrect")
            return render_template('login.html')

        @self.app.route('/')
        def index():
            if not session.get('authentifie'):
                return redirect(url_for('login'))
            return render_template('index.html')

        @self.app.route('/logout')
        def logout():
            session['authentifie'] = False
            return redirect(url_for('login'))


        # action du robot
        @self.app.route('/move', methods=['POST'])
        def move():
            if not session.get('authentifie'):
                return redirect(url_for('login'))
            direction = request.form['direction']
            
            # Ici on contrôle le robot
            self.do(self.user.print,direction) 
            
            return 'Commande envoyée : ' + direction

        @self.app.route('/switch', methods=['POST'])
        def switch():
            if not session.get('authentifie'):
                return redirect(url_for('login'))
            
            self.do(self.user.switch)
            return 'Changement d\'utilisateur'


        # retour de position 
        @self.app.route('/position')
        def position():
            return jsonify({"user":self.global_infos.get_is_web_controled()})



    



    

    



        
                
                
