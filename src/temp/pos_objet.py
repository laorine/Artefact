import math
import time
import numpy as np

from .mouvements import *
from .camera_class import *

def calcul_pos_drapeau(pos_robot, d, a1):
     x_robot = pos_robot[0]
     y_robot = pos_robot[1]
     theta = pos_robot[2]

     x= math.cos(math.radians(theta-a1))*d + x_robot
     y = math.sin(math.radians(theta-a1))*d + y_robot
     return [x,y]

async def recherche_drapeau(cam, robot) :
        #i = id-5
        liste_drapeau = [None] * 10 # x, y par drapeau
        info_cam = [None] * 10 # distances et angle2 par drapeau

        print("Début du tour 360°")

        for step in range(15):
            await robot.tourne(25)
            time.sleep(2.5)

            ids, angle1, angle2, dists = cam.detecte()

            if ids is None or len(ids) == 0:
                continue

            ids_flat = np.array(ids).flatten()
            dists_flat = np.array(dists).flatten()
            angle_flat = np.array(angle1).flatten()

            for k in range(len(ids_flat)):
                id = int(ids_flat[k])
                if 5 <= id <= 14 and info_cam[id-5] is None:
                    dist = float(dists_flat[k])
                    ang = float(angle_flat[k])
                    print(f"Analyse ID: {id} (Dist: {dist:.2f})")
                    info_cam[id-5] = [dist, ang]
                    (x,y) = calcul_pos_drapeau(robot.get_position(), dist, ang)
                    liste_drapeau[id-5]=[x,y]
            
        return liste_drapeau # liste sous la forne [[x,y], [x,y]] ou i = id-5
