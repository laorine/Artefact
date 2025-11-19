
import time
import threading
from motors.nv_deplacements2 import *




class EventManager:
    def __init__(self,data_motors,global_infos,event_queue,data_queue):
        self.global_infos = global_infos
        self.event_queue = event_queue
        self.data_queue = data_queue

        self.data_motors = data_motors  
        self.deplacements = Deplacements(data_motors)  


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
                #self.global_infos.set_is_running(False)
                self.data_motors.set_vitesse(0,0)

                self.data_queue.put("data_stop")

            case "AVANCE":
                dist = float(event_data)
                print(f"COMMANDE RECUE : AVANCE de {dist} cm")
                        
                self.deplacements.avance(dist)
                        
                self.data_queue.put("avance_done")

            case "ROTATION":
                angle = float(event_data)
                print(f"COMMANDE RECUE : ROTATION de {angle} deg")
                    
                self.deplacements.tourne(angle)
                    
                self.data_queue.put("rotation_done")

            
            case "TEST":
                    print("BOUTON TEST RECU")
                    self.deplacements.tourne(45)
                    self.data_queue.put("test_finished")
            



            case _ : 
                print("event non reconnue") 
                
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
