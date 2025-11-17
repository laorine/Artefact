
import time

from motors.checkwiring import check_procedure



class EventManager:
    def __init__(self,global_infos,event_queue,data_queue):
        self.global_infos = global_infos
        self.event_queue = event_queue
        self.data_queue = data_queue



    def run(self):

        name, event, event_data = self.event_queue.get()

        match event:

            case "MOTORS":
                data = motors_action(event)

            case "PRINT":
                print("PRINT")
                print(event_data["value"])

            case "SWITCH_USER":
                print("SWITCH_USER")
                check_procedure()
                self.global_infos.is_web_controled = not self.global_infos.is_web_controled


            case "STOP":
                print("STOP")
                self.global_infos.is_running = False

            case _ : 
                print("event non reconnue") 
                

def motors_action(event):
        print(event)
        return "données à enregistrer"
