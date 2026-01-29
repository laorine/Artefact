from math import pi, cos, sin, radians
import asyncio
#from controller import Controller 
from temp.controller import Controller 


class Deplacements:

    NB_TICKS_PAR_TOUR = 3700 
    DIAMETRE = 6.3 
    CIRCONFERANCE_ROUE = DIAMETRE * pi 
    NB_TICKS_PAR_CM = NB_TICKS_PAR_TOUR / CIRCONFERANCE_ROUE
    
    DISTANCE_ENTRE_ROUES = 14.5
    DISTANCE_360_DEGRE = DISTANCE_ENTRE_ROUES * pi 
    
    VITESSE_LIN = 40
    VITESSE_T = 35
    VITESSE_MIN = 15 
    VITESSE_MAX = 40

    CORRECTION_ROTATION_POS = 0.98  # Pour angle > 0
    CORRECTION_ROTATION_NEG = 0.98

    KP = 0.5

    def __init__(self):
        self.c = Controller()
        self.rel = self.c.new_relative()
        self.c.set_motor_shutdown_timeout(5) 
        
        self.ticks_g_total = 0
        self.ticks_d_total = 0

        self.x = -30
        self.y = -180
        self.theta = 90 #degre

    def set_position(self, x, y, theta):
        self.x = x
        self.y = y
        self.theta = theta

    def get_position(self):
        return (self.x, self.y, self.theta)

    def distance_to_ticks(self, distance : float) :
        return int(self.NB_TICKS_PAR_CM * distance)
    
    def angle_to_ticks(self, angle : float):
        distance = (self.DISTANCE_360_DEGRE* angle)/360.0
        return self.distance_to_ticks(distance)
    
    def ticks_to_angle(self, ticks):
        distance_roue = ticks / self.NB_TICKS_PAR_CM
        
        angle_reel = (distance_roue * 360.0) / self.DISTANCE_360_DEGRE
        return angle_reel
    
    def ticks_to_distance(self, ticks):
        return ticks / self.NB_TICKS_PAR_CM
    
    async def reset_encoders(self):
        self.c.get_relative_encoder_ticks(self.rel)
        self.ticks_g_total = 0
        self.ticks_d_total = 0
        await asyncio.sleep(0.1)

    def update_encoders(self):
        dg, dd = self.c.get_relative_encoder_ticks(self.rel)
        self.ticks_g_total += dg
        self.ticks_d_total += dd
        return self.ticks_g_total, self.ticks_d_total

    async def hard_stop(self):
        self.c.set_raw_motor_speed(0, 0)
        self.c.set_motor_shutdown_timeout(0.1)
        await asyncio.sleep(0.2) 
        self.c.set_motor_shutdown_timeout(5)

    async def avance(self, dist):
        
        ticks_cible = abs(self.distance_to_ticks(dist))
        sens = 1 if dist >= 0 else -1
        
        await self.reset_encoders()
        print(f"AVANCE DE {dist}cm ({ticks_cible} ticks)")

        while True:
            curr_g, curr_d = self.update_encoders()
            delta_g = abs(curr_g)
            delta_d = abs(curr_d)
            
            moyenne = (delta_g + delta_d) / 2.0

            if moyenne >= ticks_cible:
                break

            erreur = delta_g - delta_d
            correction = erreur * self.KP
            
            vg = self.VITESSE_LIN - correction
            vd = self.VITESSE_LIN + correction

            vg = max(self.VITESSE_MIN, min(vg, self.VITESSE_MAX))
            vd = max(self.VITESSE_MIN, min(vd, self.VITESSE_MAX))

            self.c.set_raw_motor_speed(int(vg * sens), int(vd * sens))
            
            await asyncio.sleep(0.05)

        await asyncio.sleep(1)
        curr_g, curr_d = self.update_encoders() 
        ticks_reels_moyen = (abs(self.ticks_g_total) + abs(self.ticks_d_total)) / 2.0
        
        dist_reelle_abs = self.ticks_to_distance(ticks_reels_moyen)
        
        if dist < 0:
            dist_reelle = -dist_reelle_abs
        else:
            dist_reelle = dist_reelle_abs

        angle_rad = radians(self.theta)
        
        # formule projection de deplacement sur les axes X et Y
        dx = dist_reelle * cos(angle_rad)
        dy = dist_reelle * sin(angle_rad)
        
        self.x += dx
        self.y += dy
        
        print("Fin avance")
        await self.hard_stop()

    async def tourne(self, angle):

        if angle >= 0:
            facteur = self.CORRECTION_ROTATION_POS
        else:
            facteur = self.CORRECTION_ROTATION_NEG
        
        if abs(angle) <= 90:
            self.VITESSE_T = 35
        elif abs(angle) <= 180:
            self.VITESSE_T = 35
        else :
            self.VITESSE_T = 35

        
        ticks_cible = abs(self.angle_to_ticks(angle)*facteur)
        
        await self.reset_encoders()
        #print(f"ROTATION DE {angle} deg ({ticks_cible} ticks)")

        while True:
            curr_g, curr_d = self.update_encoders()
            delta_g = abs(curr_g)
            delta_d = abs(curr_d)
            
            moyenne = (delta_g + delta_d) / 2.0

            if moyenne >= ticks_cible:
                break
            
            erreur = delta_g - delta_d
            correction = erreur * self.KP
            
            vg_abs = self.VITESSE_T - correction
            vd_abs = self.VITESSE_T + correction
            
            vg_abs = max(self.VITESSE_MIN, min(vg_abs, self.VITESSE_MAX))
            vd_abs = max(self.VITESSE_MIN, min(vd_abs, self.VITESSE_MAX))
            
       
            if angle > 0:
                self.c.set_raw_motor_speed(int(-vg_abs), int(vd_abs))
            else:
                self.c.set_raw_motor_speed(int(vg_abs), int(-vd_abs))
            
            await asyncio.sleep(0.05)

            
        await asyncio.sleep(1)
        ticks_reels_parcourus = (abs(self.ticks_g_total) + abs(self.ticks_d_total)) / 2.0
        angle_realise_abs = self.ticks_to_angle(ticks_reels_parcourus)
        
        if angle < 0:
            angle_realise = -angle_realise_abs
        else:
            angle_realise = angle_realise_abs

        self.theta += angle_realise
        self.theta = self.theta % 360 

        #print("Fin rotation")
        await self.hard_stop()
"""
if __name__ == "__main__":
    robot = Deplacements()

    try:
        robot.avance(20) # Avance de 20cm
        time.sleep(1)
        robot.tourne(90) # Tourne de 90 deg
        time.sleep(1)
        robot.avance(-50) # Avance de 20cm
        time.sleep(1)
        robot.tourne(-360) # Tourne de 90 deg
    except KeyboardInterrupt:
        robot.hard_stop()
        print("Arrêt urgence")"""