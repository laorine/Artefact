
import time


ACTIVE_ROBOT_IMPORT = False

if ACTIVE_ROBOT_IMPORT:
    from motors.checkwiring import check_procedure
    from motors.deplacements import Deplacements
    from motors.tests_motors import run_main_loop




class EventManager:
    def __init__(self,global_infos,event_queue,data_queue):
        self.global_infos = global_infos
        self.event_queue = event_queue
        self.data_queue = data_queue

        if ACTIVE_ROBOT_IMPORT:
            self.robot = Deplacements()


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
        print(event_data)
        time.sleep(1)


        dist = event_data   #pour les tests 
        try:

            self.robot.avance(dist)
    
            while self.robot.is_busy():
                self.robot.update()
                last_print_time = run_main_loop(last_print_time)
                time.sleep(0.01)
            #check_procedure()
        except:

            print("PROBLEMES DE MOTEURS")

        return "data_move"
    
    def turn(self,event_data):
        print(event_data)
        time.sleep(1)

        deg = event_data   #pour les tests 
        try:

            self.robot.tourne(deg)
                
            while self.robot.is_busy():
                self.robot.update()
                last_print_time = run_main_loop(last_print_time)
                time.sleep(0.01)

        except:

            print("PROBLEMES DE MOTEURS")

        return "data_move"
