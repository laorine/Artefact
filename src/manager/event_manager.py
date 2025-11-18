
import time


ACTIVE_ROBOT_IMPORT = True

if ACTIVE_ROBOT_IMPORT:
    from motors.deplacements import Deplacements
    from threading import Lock, Thread, Event


class EventManager:
    def __init__(self,global_infos,event_queue,data_queue):
        self.global_infos = global_infos
        self.event_queue = event_queue
        self.data_queue = data_queue

        if ACTIVE_ROBOT_IMPORT:
            self.robot = Deplacements()
            self.robot_lock = Lock()
        self.control_loop_active = Event() 
        self.control_loop_stop_request = Event()

        self.control_thread = Thread(target=self._run_control_loop, daemon=True)
        self.control_thread.start()

    def _run_control_loop(self):
        """
        Thread unique et permanent pour le PID et l'update. 
        Il s'active seulement quand une action est lancée.
        """
        print("Thread de contrôle PID démarré.")
        while not self.control_loop_stop_request.is_set():
            
            # Attendre qu'une action soit lancée par MOVE/TURN
            self.control_loop_active.wait() 
    
            with self.robot_lock:
                try:
                    if self.robot.is_busy():
                        self.robot.update()
                        
                        # Si l'update a terminé le mouvement (i.e. is_busy() est devenu False)
                        if not self.robot.is_busy():
                            self.control_loop_active.clear() # Désactive l'attente
                            print("Mouvement terminé par le thread de contrôle.")

                except Exception as e:
                    print(f"CRASH DANS LA BOUCLE PID : {e}")
                    self.robot.standby()
                    self.control_loop_active.clear() # Désactive l'attente
            
            # Pause pour contrôler la fréquence d'exécution
            time.sleep(0.01)
    """
    def run_action(self):
        with self.robot_lock:
            try:
                while self.robot.is_busy():
                    self.robot.update()
                    time.sleep(0.01)
            except Exception as e:
                print("ERREUR de moteur",e)"""


    def run(self):

        name, event, event_data = self.event_queue.get()

        match event:

            case "MOVE":
                data = self.move(event_data)
                self.data_queue.put(data)

            case "TURN":
                data = self.turn(event_data)
                self.data_queue.put(data)


            case "PRINT":
                print("PRINT")
                print(event_data["value"])
                self.data_queue.put("data_print")


            case "SWITCH_USER":
                print("SWITCH_USER")
                self.global_infos.switch_web_controled()

                self.data_queue.put("data_switch")

            case "STOP":
                print("STOP")
                self.global_infos.set_is_running(False)
                self.control_loop_stop_request.set()
                with self.robot_lock:
                    self.robot.request_stop() 
                    
                self.data_queue.put("data_stop")


            case _ : 
                print("event non reconnue") 
                
                

    def move(self,event_data):
        if self.control_loop_active.is_set():
            print("Action ignorée: mouvement déjà en cours.")
            return "data_ignored"
        
        print("EVENT MANAGER : MOVE ",event_data)

        try:
            dist = float(event_data)

            with self.robot_lock:
             self.robot.avance(dist)
    
            self.control_loop_active.set()

        except Exception as e:

            print(f"ERREUR INITIALISATION MOVE : {e}")

        return "data_move"
    
    def turn(self,event_data):
        if self.control_loop_active.is_set():
            print("Action ignorée: mouvement déjà en cours.")
            return "data_ignored"
        
        print("EVENT MANAGER : TURN",event_data)

        try:
            deg = float(event_data)

            with self.robot_lock:
             self.robot.tourne(deg)
                
            self.control_loop_active.set()

        except Exception as e:

            print(f"ERREUR INITIALISATION TURN : {e}")
    

        return "data_turn"
