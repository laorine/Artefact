
import time

# Web Thread
# Toutes les focntion pour avancer et tourner


import threading

ON_RASB = True
VITESSE = 60

if ON_RASB:
    from temp.controller import Controller
        

class MotorThread(threading.Thread): 

    def __init__(self, stop_event):
        super().__init__()
        
        if ON_RASB:
            self.c = Controller()
            self.rel = self.c.new_relative()
            self.c.set_motor_shutdown_timeout(2)


        self.lock = threading.Lock()

        self.vitesse_droite = 0 
        self.vitesse_gauche = 0

        self.ticks_gauche = 0
        self.ticks_droit = 0

        self.web_control = True

        self.stop_event = stop_event

        

    def switch_user(self):
        print("SWITCH")
        with self.lock:
            self.web_control = not self.web_control
            print(self.web_control)

    def get_web_control(self):
        with self.lock:
            return self.web_control


    def get_vitesse(self):
        with self.lock:
            return (self.vitesse_gauche,self.vitesse_droite)

    def set_vitesse(self,vitesse_gauche,vitesse_droite):
        with self.lock:
            print(vitesse_droite,vitesse_gauche)
            self.vitesse_gauche = vitesse_gauche
            self.vitesse_droite = vitesse_droite

    def calc_v(self,coeff_l):
        return coeff_l * VITESSE

    def update_keys(self,d):
        up = d["ArrowUp"]
        down = d["ArrowDown"]
        right = d["ArrowRight"]
        left = d["ArrowLeft"]
        
        v_g = 0
        v_d = 0

        match (up,down,right,left):
            case (True,False,False,False):
                v_g = self.calc_v(1)
                v_d = self.calc_v(1)

            case (True,False,True,False):
                v_g = self.calc_v(1.4)
                v_d = self.calc_v(1)

            case (True,False,False,True):
                v_g = self.calc_v(1)
                v_d = self.calc_v(1.4)

            case (False,True,False,False):
                v_g = self.calc_v(-1)
                v_d = self.calc_v(-1)

            case (False,True,True,False):
                v_g = self.calc_v(-1.4)
                v_d = self.calc_v(-1)

            case (False,True,False,True):
                v_g = self.calc_v(-1)
                v_d = self.calc_v(-1.4)

            case (False,False,True,False):
                v_g = self.calc_v(0.8)
                v_d = self.calc_v(-0.8)

            case (False,False,False,True):
                v_g = self.calc_v(-0.8)
                v_d = self.calc_v(0.8)

            case _ :
                v_g = self.calc_v(0)
                v_d = self.calc_v(0)

        self.set_vitesse(v_g,v_d)
        print("avance", d)


    def run(self):
        local_ticks_gauche = 0
        local_ticks_droit = 0

        if ON_RASB: 
            try :
                while not self.stop_event.is_set():
                    if self.get_web_control():

                        vitesse_gauche, vitesse_droite = self.get_vitesse()

                        self.c.set_raw_motor_speed(vitesse_gauche, vitesse_droite)

                        if vitesse_gauche != 0 and vitesse_droite != 0:
                            
                            # ticks provenant des roue 

                            (ticks_gauche, ticks_droite) = self.c.get_relative_encoder_ticks(self.rel)
                            local_ticks_gauche += ticks_gauche
                            local_ticks_droit += ticks_droite

                        else:
                            #self.c.set_motor_shutdown_timeout(0.1)

                            self.ticks_gauche = local_ticks_gauche
                            self.ticks_droit = local_ticks_droit


                            local_ticks_gauche = 0
                            local_ticks_droit = 0
                            self.c.get_relative_encoder_ticks(self.rel)
                        
                        time.sleep(0.05)
            except Exception as e:
                print(f"Erreur dans le thread manuel : {e}")

            finally:
                print("Arrêt du mode manuel")
                self.c.set_raw_motor_speed(0, 0)
                
                




            










     


