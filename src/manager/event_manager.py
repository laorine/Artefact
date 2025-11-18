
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

            case "MOVE":
                data = motors_action(event_data)
                self.data_queue.put("data_move")


            case "PRINT":
                print("PRINT")
                print(event_data["value"])
                self.data_queue.put("data_print")


            case "SWITCH_USER":
                print("SWITCH_USER")
                #check_procedure()
                self.global_infos.switch_web_controled()

                self.data_queue.put("data_switch")

            case "STOP":
                print("STOP")
                self.global_infos.set_is_running(False)
                self.data_queue.put("data_stop")


            case _ : 
                print("event non reconnue") 
                

def motors_action(event_data):
        print(event_data)
        try:
            check_procedure()

        except:
            print("PROBLEMES DE MOTEURS")

        return "données à enregistrer"
