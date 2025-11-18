
import time


ACTIVE_ROBOT_IMPORT = True

if ACTIVE_ROBOT_IMPORT:
    from motors.deplacements import Deplacements
    from threading import Lock


class EventManager:
    def __init__(self,global_infos,event_queue,data_queue):
        self.global_infos = global_infos
        self.event_queue = event_queue
        self.data_queue = data_queue

        if ACTIVE_ROBOT_IMPORT:
            self.robot = Deplacements()
            self.robot_lock = Lock()

    def run_action(self):
        with self.robot_lock:
            try:
                while self.robot.is_busy():
                    self.robot.update()
                    time.sleep(0.01)
            except Exception as e:
                print("ERREUR de moteur",e)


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
                self.data_queue.put("data_stop")


            case _ : 
                print("event non reconnue") 
                
                

    def move(self,event_data):
        print("EVENT MANAGER : MOVE ",event_data)

        try:
            dist = float(event_data)

            with self.robot_lock:
             self.robot.avance(dist)
    
            self.run_action()

        except Exception as e:

            print(f"ERREUR INITIALISATION MOVE : {e}")

        return "data_move"
    
    def turn(self,event_data):
        print("EVENT MANAGER : TURN",event_data)

        try:
            deg = float(event_data)

            with self.robot_lock:
             self.robot.tourne(deg)
                
            self.run_action()

        except Exception as e:

            print(f"ERREUR INITIALISATION TURN : {e}")
    

        return "data_turn"
