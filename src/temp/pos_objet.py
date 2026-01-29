import math
import time
import numpy as np

from .mouvements import *
from .camera_class import *
from .triangulation2 import *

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

        #### triangulation
        detected_balise = [False] * 4
        infos_balise = [None] * 4 #distances, angle1
        compteur_balise = []
        pos=None
        ###

        print("Début du tour 360°")

        for step in range(15):
            await robot.tourne(25)
            await asyncio.sleep(2)

            ids, angle1, angle2, dists = cam.detecte()

            if ids is None or len(ids) == 0:
                continue

            ids_flat = np.array(ids).flatten()
            dists_flat = np.array(dists).flatten()
            angle_flat = np.array(angle1).flatten()

            for k in range(len(ids_flat)):
                id = int(ids_flat[k])
                dist = float(dists_flat[k])
                ang = float(angle_flat[k])
                print(f"Analyse ID: {id} (Dist: {dist:.2f})")
                if 5 <= id <= 14 and info_cam[id-5] is None:
                    
                    info_cam[id-5] = [dist, ang]
                    (x,y) = calcul_pos_drapeau(robot.get_position(), dist, ang)
                    liste_drapeau[id-5]=[x,y]
### balise
                if 1 <= id <= 4 and not detected_balise[id - 1]:
                     compteur_balise.append(id)
                     detected_balise[id - 1] = True
                     infos_balise[id - 1] = [dist, ang]

                if len(compteur_balise) == 3 :
                    ids_ok = [i + 1 for i in range(4) if detected_balise[i]]
                    print("ids_ok :")
                    print(str(ids_ok))
                    d_ok = {i + 1: infos_balise[i][0] for i in range(4) if detected_balise[i]}
                    n = len(ids_ok)

                    if n >= 3:
                        pos = triangulation_3_balises(ids_ok, d_ok)
                        if pos is not None:
                            print("Position estimée (3 balises) :", pos ,"angle robot :", angle_pos_robot(pos),"secteur1 :", secteur1(pos),"secteur2 :", secteur2(pos))
                            id_dernier_balise = compteur_balise[-1]
                            theta = trouver_angle_robot(pos,id_dernier_balise , infos_balise[id_dernier_balise -1][1])
                            pos = pos + [theta]
                    else :
                        pos = None
    
        return liste_drapeau, pos # liste sous la forne [[x,y], [x,y]] ou i = id-5
