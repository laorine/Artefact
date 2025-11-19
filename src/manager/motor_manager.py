
import threading
ON_RASB = True

if ON_RASB:
    from motors.controller import *


class MotorData:
    def __init__(self):
        self.lock = threading.Lock()

        self.vitesse_droite = 0 
        self.vitesse_gauche = 0

        self.ticks_gauche = 0
        self.ticks_droit = 0

    def get_vitesse(self):
        with self.lock:
            return (self.vitesse_gauche,self.vitesse_droite)

    def set_vitesse(self,vitesse_gauche,vitesse_droite):
        with self.lock:
            print(vitesse_droite,vitesse_gauche)
            self.vitesse_gauche = vitesse_gauche
            self.vitesse_droite = vitesse_droite

    def add_ticks(self, delta_gauche, delta_droit):
        with self.lock:
            self.ticks_gauche += delta_gauche
            self.ticks_droit += delta_droit

    def get_ticks(self):
        with self.lock:
            return self.ticks_gauche, self.ticks_droit

    def set_ticks(self,ticks_gauche,ticks_droit):
        with self.lock:
            self.ticks_gauche = ticks_gauche
            self.ticks_droit = ticks_droit

class MotorThread(threading.Thread): 

    def __init__(self, data_motors, stop_event):
        super().__init__()
        
        if ON_RASB:
            self.c = Controller()
            self.rel = self.c.new_relative()

        self.data_motors = data_motors
        self.stop_event = stop_event

        self.c.set_motor_shutdown_timeout(2)

        self.local_ticks_gauche = 0
        self.local_ticks_droit = 0
        self.deplacements = None


    def set_deplacements(self, deplacement):
        self.deplacements = deplacement


    def run(self):

        if ON_RASB: 
            while not self.stop_event.is_set():

                
                vitesse_gauche, vitesse_droite = self.data_motors.get_vitesse()
                #print("vitesse gauche",vitesse_gauche,"vitesse droite",vitesse_droite)

                self.c.set_raw_motor_speed(vitesse_gauche, vitesse_droite)

                if vitesse_gauche != 0 and vitesse_droite != 0:
                    self.c.set_motor_shutdown_timeout(2)

                    # code des motors à mettre



                    # ticks provenant des roue 

                    (ticks_gauche, ticks_droite) = self.c.get_relative_encoder_ticks(self.rel)
                    self.local_ticks_gauche += ticks_gauche
                    self.local_ticks_droit += ticks_droite
                    #self.data_motors.add_ticks(ticks_gauche, ticks_droite)
                    #self.c.set_raw_motor_speed(vitesse_gauche, vitesse_droite)

                else:
                    self.c.set_motor_shutdown_timeout(0.1)
                    self.data_motors.set_ticks(self.local_ticks_gauche,self.local_ticks_droit)
                    self.local_ticks_gauche = 0
                    self.local_ticks_droit = 0
                    self.c.get_relative_encoder_ticks(self.rel)
                    



            










     

