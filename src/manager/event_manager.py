
import time
import threading




class EventManager:
    def __init__(self,data_motors,global_infos,event_queue,data_queue):
        self.global_infos = global_infos
        self.event_queue = event_queue
        self.data_queue = data_queue

        self.data_motors = data_motors  
        self.deplacements = Deplacements(data_motors)  


    def run(self):
        print("EVENT")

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
                #self.global_infos.set_is_running(False)
                self.data_motors.set_vitesse(0,0)

                self.data_queue.put("data_stop")

            case "MOVE_WEB":
                data = self.move_web(event_data)
                self.data_queue.put("data_move_web")


            case _ : 
                print("event non reconnue") 

    def move_web(self,d):

        print("MOVE WEB")

        up = d["ArrowUp"]
        down = d["ArrowDown"]
        right = d["ArrowRight"]
        left = d["ArrowLeft"]
        

        match (up,down,right,left):
            case (True,False,False,False):
                self.data_motors.set_vitesse(40,40)

            case (True,False,True,False):
                self.data_motors.set_vitesse(50,40)

            case (True,False,False,True):
                self.data_motors.set_vitesse(40,50)

            case (False,True,False,False):
                self.data_motors.set_vitesse(-40,-40)

            case (False,True,True,False):
                self.data_motors.set_vitesse(-50,-40)

            case (False,True,False,True):
                self.data_motors.set_vitesse(-40,-50)

            case (False,False,True,False):
                self.data_motors.set_vitesse(30,-30)

            case (False,False,False,True):
                self.data_motors.set_vitesse(-30,30)

            case _ :
                self.data_motors.set_vitesse(0,0)

        return "data_move"
                

    def move(self,event_data):
        print("EVENT MANAGER : MOVE ",event_data)


        signe = event_data   #pour les tests 
        vitesse = 30

        try:
            print("set vitesse move ")    
            self.data_motors.set_vitesse(signe*vitesse,signe*vitesse)

            
        except Exception as e :

            print("PROBLEMES DE MOTEURS MOVE",e)

        return "data_move"
    
    def turn(self,event_data):
        print("EVENT MANAGER : TURN",event_data)

        signe = event_data   #pour les tests 
        vitesse = 20
        try:

            print("set vitesse turn ")    
            self.data_motors.set_vitesse(-signe*vitesse,signe*vitesse)

                
            #self.run_action()

        except Exception as e:

            print("PROBLEMES DE MOTEURS TURN ", e)

        return "data_turn"
